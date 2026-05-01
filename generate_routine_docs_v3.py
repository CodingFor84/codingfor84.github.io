#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate per-routine raw text files and VitePress markdown documentation for
TI-83 Plus OS routines.

Pipeline:
  1. Split source-material/83psysroutines.txt into exact raw routine blocks and
     write one raw .txt per routine to source-material/tios-system-raw/.
  2. Parse those raw files into final markdown in content/tios-system/.

Bundled routine entries (comma-separated names) each get their own raw file and
their own markdown file, all sharing the same original raw block.
"""

import os
import re
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent
SOURCE_FILE = ROOT_DIR / 'source-material' / '83psysroutines.txt'
RAW_OUTPUT_DIR = ROOT_DIR / 'source-material' / 'tios-system-raw'
OUTPUT_DIR = ROOT_DIR / 'content' / 'tios-system'

# Manually crafted template files - never overwrite.
PRESERVED = {
    'index.md',
    # 'Bit_VertSplit.md',
    # 'CheckSplitFlag.md',
    # 'ClearRow.md',
    # 'ClrLCD.md',
}

MIN_LINK_NAME_LEN = 4
SKIP_LINK_NAMES = set()


# -- Regex patterns -----------------------------------------------------------

TOP_FIELD_RE = re.compile(
    r'^(Category|Description|Inputs?|Outputs?'
    r'|Registers\s+destroyed|RAM\s+used|Ram\s+[Uu]sed'
    r'|Remarks|Example)\s*:(.*)$',
    re.IGNORECASE,
)

SUB_FIELD_RE = re.compile(r'^(Registers|Flags|Others)\s*:(.*)$', re.IGNORECASE)
SEPARATOR_RE = re.compile(r'(?m)^-{5,}\s*$')

FENCE_RE = re.compile(r'(```.*?```)', re.DOTALL)
PROTECT_RE = re.compile(r'\[[^\]]*\]\([^)]*\)|`[^`\n]+`', re.DOTALL)

LABEL_ONLY_RE = re.compile(r'^[A-Za-z_][A-Za-z0-9_]*:$')
LABEL_WITH_CODE_RE = re.compile(r'^([A-Za-z_][A-Za-z0-9_]*:)\s+(.+)$')
TABLE_ROW_RE = re.compile(r'^[A-Za-z0-9_>\-\(\)!\+\^]+(?:\s{2,}\S+){2,}$')
TABLE_OPCODE_ROW_RE = re.compile(r'^(?:OP|t)[A-Za-z0-9_]+\b')

MONOSPACE_RE = re.compile(
    r'\b(?:AF|BC|DE|HL|SP|PC|IX|IY)\b'
    r'|\b(?:OP\d{1,2}|FPS\d{1,2}|FPST)\b'
    r'|\b(?:penCol|penRow|curRow|curCol|fracDrawLFont|textInverse|textEraseBelow|'
    r'textWrite|textFlags|sGrFlags|fontFlags|editOpen|editFlags)\b'
    r'|\b[a-z][A-Za-z0-9]*(?:Flags|Flag|Flg|Row|Col|Mode|Counter|Ptr|Addr|'
    r'Lock|Open|Write|Save|Override|Split|Able|Draw)\b'
    r'|\b(?:Sin|Cos|Tan|ASin|ACos|ATan|ln|log|sqrt)\('
)


ASM_OPS = {
    'ADC', 'ADD', 'AND', 'APPOFFERR', 'APPONERR', 'BIT', 'B_CALL', 'B_JUMP',
    'CALL', 'CCF', 'CP', 'CPL', 'DB', 'DEFB', 'DEFM', 'DEFW', 'DEC', 'DI',
    'DJNZ', 'DS', 'DW', 'EI', 'EX', 'EXX', 'HALT', 'IM', 'IN', 'INC', 'JP',
    'JR', 'LD', 'LDDR', 'LDI', 'LDIR', 'NEG', 'NOP', 'OR', 'OTDR', 'OTIR',
    'OUT', 'POP', 'PUSH', 'RES', 'RET', 'RETI', 'RETN', 'RL', 'RLA', 'RLC',
    'RLCA', 'RLD', 'RR', 'RRA', 'RRC', 'RRCA', 'RRD', 'RST', 'SBC', 'SCF',
    'SET', 'SLA', 'SLL', 'SRA', 'SRL', 'SUB', 'XOR',
}


# -- Source reading / raw export ---------------------------------------------

def read_original_source():
    with open(SOURCE_FILE, encoding='utf-8') as handle:
        return handle.read()


def normalize_text(text):
    """Normalize PDF-conversion artifacts for final markdown only."""
    return text.replace('\ufffd', '-')


def split_into_raw_blocks(source_text):
    """Return exact block contents between separator lines."""
    matches = list(SEPARATOR_RE.finditer(source_text))
    if not matches:
        return [source_text] if source_text.strip() else []

    blocks = []
    previous_end = matches[0].end()
    for match in matches[1:]:
        block = source_text[previous_end:match.start()]
        if block.strip():
            blocks.append(block)
        previous_end = match.end()

    tail = source_text[previous_end:]
    if tail.strip():
        blocks.append(tail)

    return blocks


def split_block_into_entries(block_text):
    """Split a separator block into one or more routine entries."""
    lines = block_text.splitlines(True)
    category_indices = []

    for index, line in enumerate(lines):
        match = TOP_FIELD_RE.match(line.strip())
        if match and match.group(1).lower() == 'category':
            category_indices.append(index)

    if len(category_indices) <= 1:
        return [block_text] if block_text.strip() else []

    starts = []
    for category_index in category_indices:
        start = category_index
        while start > 0 and lines[start - 1].strip():
            start -= 1
        starts.append(start)

    entries = []
    for index, start in enumerate(starts):
        end = starts[index + 1] if index + 1 < len(starts) else len(lines)
        entry_text = ''.join(lines[start:end])
        if entry_text.strip():
            entries.append(entry_text)

    return entries


def write_raw_files(blocks):
    """Write one raw file per routine name, preserving block text exactly."""
    RAW_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    written = 0
    skipped_blocks = 0
    routine_names = []

    for block in blocks:
        entries = split_block_into_entries(block)
        parsed_any = False

        for entry in entries:
            parsed = parse_block(entry)
            if parsed is None:
                continue

            parsed_any = True
            names, _fields = parsed
            for name in names:
                path = RAW_OUTPUT_DIR / (name + '.txt')
                with open(path, 'w', encoding='utf-8', newline='') as handle:
                    handle.write(entry)
                routine_names.append(name)
                written += 1

        if not parsed_any:
            skipped_blocks += 1

    return written, skipped_blocks, sorted(set(routine_names), key=len, reverse=True)


# -- Parsing -----------------------------------------------------------------

def parse_block(block_text):
    """
    Parse one routine block.

    Returns (names, fields) where:
      names  - list of routine names in this block
      fields - dict of extracted field data

    Returns None for blocks that do not contain a Category: line.
    """
    lines = block_text.splitlines()

    category_index = None
    for index, line in enumerate(lines):
        match = TOP_FIELD_RE.match(line.strip())
        if match and match.group(1).lower() == 'category':
            category_index = index
            break

    if category_index is None:
        return None

    name_lines = []
    for line in lines[:category_index]:
        stripped = line.strip()
        if stripped and stripped.lower() != 'none':
            name_lines.append(stripped)

    if not name_lines:
        return None

    raw_name = ' '.join(name_lines)
    names = [name.strip() for name in re.split(r',\s*', raw_name) if name.strip()]
    if not names:
        return None

    fields = parse_fields(lines[category_index:])
    return names, fields


def parse_fields(lines):
    """Parse fields while preserving raw indentation in Remarks and Example."""
    acc = {
        'category': [],
        'description': [],
        'inputs': [],
        'inputs_registers': [],
        'inputs_flags': [],
        'inputs_others': [],
        'outputs': [],
        'outputs_registers': [],
        'outputs_flags': [],
        'outputs_others': [],
        'registers_destroyed': [],
        'ram_used': [],
        'remarks': [],
        'example': [],
    }

    state = None
    sub_state = None
    blank_seen = False

    for line in lines:
        stripped = line.strip()

        top_match = TOP_FIELD_RE.match(stripped)
        if top_match:
            keyword = top_match.group(1).lower()
            value = top_match.group(2).strip()
            raw_value = line.split(':', 1)[1].rstrip('\r')

            if keyword == 'category':
                state = 'category'
            elif keyword == 'description':
                state = 'description'
            elif keyword in ('inputs', 'input'):
                state = 'inputs'
            elif keyword in ('outputs', 'output'):
                state = 'outputs'
            elif 'destroyed' in keyword:
                state = 'registers_destroyed'
            elif 'ram' in keyword or 'used' in keyword:
                state = 'ram_used'
            elif keyword == 'remarks':
                state = 'remarks'
            elif keyword == 'example':
                state = 'example'

            sub_state = None
            blank_seen = False

            if state in ('remarks', 'example'):
                if raw_value.strip():
                    acc[state].append(raw_value.rstrip())
            elif value:
                if state in ('inputs', 'outputs'):
                    acc[state + '_others'].append(value)
                else:
                    acc[state].append(value)
            continue

        if state in ('inputs', 'outputs'):
            sub_match = SUB_FIELD_RE.match(stripped)
            if sub_match:
                sub_keyword = sub_match.group(1).lower()
                value = sub_match.group(2).strip()
                sub_state = sub_keyword
                blank_seen = False
                if value:
                    acc[state + '_' + sub_state].append(value)
                continue

        if not stripped:
            blank_seen = True
            if state in ('remarks', 'example'):
                acc[state].append('')
            elif state == 'description':
                acc[state].append('')
            elif state == 'example':
                acc['example'].append('')
            continue

        if (stripped.lower() == 'none' and sub_state and state in ('inputs', 'outputs') and blank_seen):
            continue

        if state in ('remarks', 'example'):
            acc[state].append(line.rstrip())
        elif sub_state and state in ('inputs', 'outputs'):
            acc[state + '_' + sub_state].append(stripped)
        elif state:
            acc[state].append(stripped)

    def join_inline(parts):
        cleaned = [part for part in parts if part]
        return ' '.join(cleaned)

    def should_split_description(line, next_line):
        current = line.strip()
        following = next_line.strip()
        if not current or not following:
            return False
        if not current.endswith('.'):
            return False
        # Heuristic: if this sentence-ending line could still fit the next word,
        # the source likely intended a paragraph break at this line boundary.
        if len(current) > 88:
            return False
        next_word = following.split()[0]
        return (len(current) + 1 + len(next_word)) <= 88

    def join_description(parts):
        paragraphs = []
        current = []

        for index, part in enumerate(parts):
            stripped = part.strip()
            if not stripped:
                if current:
                    paragraphs.append(' '.join(current))
                    current = []
                continue

            current.append(stripped)

            next_line = parts[index + 1] if index + 1 < len(parts) else ''
            if should_split_description(stripped, next_line):
                paragraphs.append(' '.join(current))
                current = []

        if current:
            paragraphs.append(' '.join(current))

        return '\n\n'.join(paragraphs)

    def join_cell(parts):
        cleaned = [part for part in parts if part]
        return ' <br> '.join(cleaned) if cleaned else ''

    def join_multiline(parts):
        cleaned = list(parts)
        while cleaned and not cleaned[0].strip():
            cleaned.pop(0)
        while cleaned and not cleaned[-1].strip():
            cleaned.pop()
        return '\n'.join(cleaned)

    acc['inputs_others'] = acc['inputs'] + acc['inputs_others']
    acc['outputs_others'] = acc['outputs'] + acc['outputs_others']

    return {
        'category': join_inline(acc['category']),
        'description': join_description(acc['description']),
        'inputs_registers': join_cell(acc['inputs_registers']),
        'inputs_flags': join_cell(acc['inputs_flags']),
        'inputs_others': join_cell(acc['inputs_others']),
        'outputs_registers': join_cell(acc['outputs_registers']),
        'outputs_flags': join_cell(acc['outputs_flags']),
        'outputs_others': join_cell(acc['outputs_others']),
        'registers_destroyed': join_cell(acc['registers_destroyed']),
        'ram_used': join_cell(acc['ram_used']),
        'remarks': join_multiline(acc['remarks']),
        'example': join_multiline(acc['example']),
    }


# -- Mixed prose/code rendering ----------------------------------------------

def classify_content_line(line):
    stripped = line.strip()
    if not stripped:
        return 'blank'

    if stripped.startswith('Combinations Available:'):
        return 'table'
    if stripped in ('(x)', '(y)', 'Byte', 'Btye'):
        return 'table'
    if re.match(r'^\d{2}\s{2,}\S+', stripped):
        return 'table'

    if stripped.endswith('equates and functions'):
        return 'table'
    if stripped.startswith('Equate') and 'Function' in stripped:
        return 'table'
    if TABLE_OPCODE_ROW_RE.match(stripped) and len(re.findall(r'\s{2,}', stripped)) >= 1 and len(stripped.split()) >= 2:
        return 'table'
    if TABLE_ROW_RE.match(stripped) and stripped.split(None, 1)[0].upper() not in ASM_OPS:
        return 'table'

    if stripped.startswith('Note:'):
        return 'prose'
    if stripped.startswith('Same as:'):
        return 'prose'
    if stripped.startswith('Set ') and '=' in stripped:
        return 'prose'
    if stripped.startswith('Set ') and '=' not in stripped and len(stripped.split()) > 3:
        return 'prose'
    if stripped.startswith('Set the '):
        return 'prose'
    if stripped.startswith(('Display ', 'Draw ', 'Parse ', 'Copy ', 'Delete ', 'Find ', 'A loop ', 'To ')):
        return 'prose'

    if LABEL_ONLY_RE.match(stripped):
        return 'code'
    if LABEL_WITH_CODE_RE.match(stripped):
        return 'code'

    if stripped.startswith('RET CA ='):
        return 'prose'
    if stripped.startswith('See '):
        return 'prose'
    if stripped.startswith('For ') and len(stripped.split()) > 4:
        return 'prose'
    if stripped.startswith('A ') and len(stripped.split()) > 4:
        return 'prose'
    if stripped[0].islower():
        return 'prose'
    if re.match(r'^[0-9A-Fa-f]{2,4}h,', stripped):
        return 'prose'
    if stripped.startswith('(') and stripped.endswith(')'):
        return 'prose'
    if re.match(r'^[A-Za-z][A-Za-z0-9_ ]*:$', stripped) and ' ' in stripped[:-1]:
        return 'prose'
    if stripped.startswith(';'):
        return 'code'

    first_token = stripped.split(None, 1)[0].upper()
    if first_token in ASM_OPS:
        return 'code'

    return 'prose'


def split_mixed_content(text):
    lines = text.splitlines()

    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()

    if not lines:
        return []

    segments = []
    current_kind = None
    current_lines = []

    for line in lines:
        kind = classify_content_line(line)

        if kind == 'blank':
            if current_lines:
                current_lines.append('')
            continue

        if current_kind is None:
            current_kind = kind
            current_lines = [line]
            continue

        if kind == current_kind:
            current_lines.append(line)
            continue

        segments.append((current_kind, trim_blank_edges(current_lines)))
        current_kind = kind
        current_lines = [line]

    if current_lines:
        segments.append((current_kind, trim_blank_edges(current_lines)))

    return [(kind, lineset) for kind, lineset in segments if lineset]


def trim_blank_edges(lines):
    cleaned = list(lines)
    while cleaned and not cleaned[0].strip():
        cleaned.pop(0)
    while cleaned and not cleaned[-1].strip():
        cleaned.pop()
    return cleaned


def render_prose(lines):
    paragraphs = []
    current = []

    for line in lines:
        stripped = line.strip()
        if not stripped:
            if current:
                paragraphs.append(' '.join(current))
                current = []
            continue
        current.append(stripped)

    if current:
        paragraphs.append(' '.join(current))

    return '\n\n'.join(paragraphs)


def split_table_cells(line):
    stripped = line.strip()
    if not stripped:
        return []
    return [cell for cell in re.split(r'\s{2,}', stripped) if cell]


def render_markdown_table(headers, rows):
    if not headers:
        return ''

    width = len(headers)
    normalized_rows = []
    for row in rows:
        padded = list(row[:width]) + [''] * max(0, width - len(row))
        normalized_rows.append(padded[:width])

    header_line = '| ' + ' | '.join(headers) + ' |'
    sep_line = '| ' + ' | '.join(['---'] * width) + ' |'
    body_lines = ['| ' + ' | '.join(row) + ' |' for row in normalized_rows]
    return '\n'.join([header_line, sep_line] + body_lines)


def try_render_wrapped_pair_table(lines):
    cleaned = [line.strip() for line in lines if line.strip()]
    if len(cleaned) < 3:
        return None

    title = None
    header_index = 0
    if cleaned[0].endswith('equates and functions'):
        title = cleaned[0]
        header_index = 1

    if header_index >= len(cleaned):
        return None

    header_cells = split_table_cells(cleaned[header_index])
    if len(header_cells) < 4 or len(header_cells) % 2 != 0:
        return None

    first_left = header_cells[0].lower()
    first_right = header_cells[1].lower()
    repeating_pair = True
    for index in range(2, len(header_cells), 2):
        if header_cells[index].lower() != first_left or header_cells[index + 1].lower() != first_right:
            repeating_pair = False
            break

    if not repeating_pair:
        return None

    rows = []
    equate_token_re = re.compile(r'\bOP[A-Za-z0-9_]+\b|\bt[A-Z][A-Za-z0-9_]*\b|\bPacos\b|\bOpnegate\b')
    for line in cleaned[header_index + 1:]:
        if line.startswith('Note:'):
            break

        matches = list(equate_token_re.finditer(line))
        if not matches:
            continue

        for index, match in enumerate(matches):
            left = match.group(0).strip()
            right_start = match.end()
            right_end = matches[index + 1].start() if index + 1 < len(matches) else len(line)
            right = line[right_start:right_end].strip()
            if left or right:
                rows.append([left, right])

    if not rows:
        return None

    table = render_markdown_table(header_cells[:2], rows)
    if title:
        return title + '\n\n' + table
    return table


def try_render_byte_table(lines):
    cleaned = [line.strip() for line in lines if line.strip()]
    if not cleaned:
        return None

    has_byte_marker = any(line in ('Byte', 'Btye') for line in cleaned)
    byte_rows = []
    for line in cleaned:
        if line in ('Byte', 'Btye'):
            continue
        match = re.match(r'^(\d{2})\s{2,}(.+)$', line)
        if match:
            byte_rows.append([match.group(1), match.group(2).strip()])

    if not has_byte_marker or len(byte_rows) < 2:
        return None

    return render_markdown_table(['Byte', 'Description'], byte_rows)


def render_preformatted(lines):
    wrapped_pair_table = try_render_wrapped_pair_table(lines)
    if wrapped_pair_table:
        return wrapped_pair_table

    byte_table = try_render_byte_table(lines)
    if byte_table:
        return byte_table

    nonblank = [line for line in lines if line.strip()]
    if not nonblank:
        return ''

    indents = [len(line) - len(line.lstrip()) for line in nonblank]
    common_indent = min(indents) if indents else 0
    rendered = [line[common_indent:].rstrip() for line in lines]

    while rendered and not rendered[0].strip():
        rendered.pop(0)
    while rendered and not rendered[-1].strip():
        rendered.pop()

    if not rendered:
        return ''

    return '```\n' + '\n'.join(rendered) + '\n```'


def split_code_comment(text):
    if ';' not in text:
        return text.strip(), None
    code, comment = text.split(';', 1)
    return code.strip(), comment.strip()


def normalize_code_text(text):
    return re.sub(r'\s+', ' ', text.strip())


def parse_code_line(line):
    stripped = line.strip()
    if not stripped:
        return {'kind': 'blank'}

    if stripped == ';':
        return {'kind': 'blank'}

    if LABEL_ONLY_RE.match(stripped):
        return {'kind': 'label', 'label': stripped}

    label_match = LABEL_WITH_CODE_RE.match(stripped)
    if label_match:
        label = label_match.group(1)
        rest = label_match.group(2)
        code_text, comment = split_code_comment(rest)
        return {
            'kind': 'label_code',
            'label': label,
            'code': normalize_code_text(code_text),
            'comment': comment,
        }

    if stripped.startswith(';'):
        return {'kind': 'comment', 'comment': stripped[1:].strip()}

    code_text, comment = split_code_comment(stripped)
    return {
        'kind': 'instruction',
        'code': normalize_code_text(code_text),
        'comment': comment,
    }


def render_code_prefix(entry):
    if entry['kind'] == 'instruction':
        return '    ' + entry['code']
    if entry['kind'] == 'label':
        return entry['label']
    if entry['kind'] == 'label_code':
        return entry['label'] + '    ' + entry['code']
    return ''


def format_code_block(lines):
    entries = [parse_code_line(line) for line in lines]

    comment_column = 0
    for entry in entries:
        if entry['kind'] in ('instruction', 'label_code') and entry.get('comment'):
            comment_column = max(comment_column, len(render_code_prefix(entry)))

    if comment_column:
        comment_column += 2
    else:
        comment_column = 4

    rendered = []
    for entry in entries:
        kind = entry['kind']

        if kind == 'blank':
            rendered.append('')
            continue

        if kind == 'label':
            rendered.append(entry['label'])
            continue

        if kind == 'comment':
            if entry['comment']:
                rendered.append((' ' * comment_column) + '; ' + entry['comment'])
            else:
                rendered.append('')
            continue

        prefix = render_code_prefix(entry)
        comment = entry.get('comment')
        if comment:
            rendered.append(prefix.ljust(comment_column) + '; ' + comment)
        else:
            rendered.append(prefix)

    while rendered and not rendered[0].strip():
        rendered.pop(0)
    while rendered and not rendered[-1].strip():
        rendered.pop()

    return '\n'.join(rendered)


def render_mixed_section(text):
    segments = split_mixed_content(text)
    if not segments:
        return ''

    rendered_parts = []
    for kind, lines in segments:
        if kind == 'prose':
            prose = render_prose(lines)
            if prose:
                rendered_parts.append(prose)
        elif kind == 'table':
            table = render_preformatted(lines)
            if table:
                rendered_parts.append(table)
        else:
            code = format_code_block(lines)
            if code:
                rendered_parts.append('```asm\n' + code + '\n```')

    return '\n\n'.join(rendered_parts)


def format_registers_destroyed(value):
    # Scope single-letter accumulator wrapping to the Registers destroyed field only.
    return re.sub(r'(?<!`)\bA\b(?!`)', r'`A`', value)


def maybe_build_exchange_matrix(group_names):
    if not group_names:
        return None

    pairs = []
    for name in group_names:
        match = re.fullmatch(r'(OP\d+)Ex(OP\d+)', name)
        if not match:
            return None
        left = match.group(1)
        right = match.group(2)
        pairs.append((left, right))

    if not pairs:
        return None

    registers = sorted({reg for pair in pairs for reg in pair}, key=lambda token: int(token[2:]))
    matrix = {left: {right: False for right in registers} for left in registers}
    for left, right in pairs:
        matrix[left][right] = True
        matrix[right][left] = True

    headers = ['(x)'] + ['`' + reg + '`' for reg in registers]
    rows = []
    for left in registers:
        row = ['`' + left + '`']
        for right in registers:
            row.append('X' if matrix[left][right] else '')
        rows.append(row)

    return 'Combinations Available:\n\n' + render_markdown_table(headers, rows)


def render_remarks_with_overrides(remarks_text, group_names):
    if not remarks_text.strip():
        return ''

    exchange_matrix = maybe_build_exchange_matrix(group_names)
    if exchange_matrix and 'Combinations Available:' in remarks_text:
        before, _sep, _after = remarks_text.partition('Combinations Available:')
        before_rendered = render_mixed_section(before)
        if before_rendered:
            return before_rendered + '\n\n' + exchange_matrix
        return exchange_matrix

    return render_mixed_section(remarks_text)


# -- Markdown generation ------------------------------------------------------

def cell(value, fallback='None'):
    cleaned = value.strip() if value else ''
    return cleaned if cleaned else fallback


def has_io_section(fields, prefix):
    for suffix in ('registers', 'flags', 'others'):
        if fields.get(prefix + '_' + suffix, '').strip():
            return True
    return False


def add_links_to_segment(text, pattern):
    if not text or pattern is None:
        return text

    output = []
    position = 0
    for match in PROTECT_RE.finditer(text):
        plain = text[position:match.start()]
        if plain:
            output.append(pattern.sub(lambda m: '[' + m.group(0) + '](' + m.group(0) + ')', plain))
        output.append(match.group(0))
        position = match.end()

    tail = text[position:]
    if tail:
        output.append(pattern.sub(lambda m: '[' + m.group(0) + '](' + m.group(0) + ')', tail))

    return ''.join(output)


def add_monospace_to_segment(text):
    if not text:
        return text

    output = []
    position = 0
    for match in PROTECT_RE.finditer(text):
        plain = text[position:match.start()]
        if plain:
            updated = MONOSPACE_RE.sub(lambda m: '`' + m.group(0) + '`', plain)
            output.append(updated)
        output.append(match.group(0))
        position = match.end()

    tail = text[position:]
    if tail:
        updated = MONOSPACE_RE.sub(lambda m: '`' + m.group(0) + '`', tail)
        output.append(updated)

    return ''.join(output)


def add_monospace_to_markdown(markdown):
    parts = FENCE_RE.split(markdown)
    output = []
    for index, part in enumerate(parts):
        if index % 2 == 1:
            output.append(part)
        else:
            output.append(add_monospace_to_segment(part))
    return ''.join(output)


def add_links_to_markdown(markdown, current_name, all_names):
    candidates = [
        name for name in all_names
        if name != current_name and len(name) >= MIN_LINK_NAME_LEN and name not in SKIP_LINK_NAMES
    ]
    if not candidates:
        return markdown

    pattern = re.compile(r'\b(?:' + '|'.join(re.escape(name) for name in candidates) + r')\b')

    parts = FENCE_RE.split(markdown)
    output = []
    for index, part in enumerate(parts):
        if index % 2 == 1:
            output.append(part)
        else:
            output.append(add_links_to_segment(part, pattern))
    return ''.join(output)


def generate_markdown(name, fields, routine_names, group_names=None):
    parts = ['# ' + name, '']

    description = fields.get('description', '').strip()
    if description:
        parts.append(description)
        parts.append('')

    if group_names and len(group_names) > 1:
        see_also = ', '.join('[' + group_name + '](' + group_name + ')' for group_name in group_names)
        parts.append('See also: ' + see_also)
        parts.append('')

    parts.append('--|--')
    parts.append('Category:            | ' + cell(fields.get('category')))

    if has_io_section(fields, 'inputs'):
        parts.append('Inputs:              ||')
        parts.append('    --- Registers:   | ' + cell(fields.get('inputs_registers')))
        parts.append('    --- Flags:       | ' + cell(fields.get('inputs_flags')))
        parts.append('    --- Others:      | ' + cell(fields.get('inputs_others')))

    if has_io_section(fields, 'outputs'):
        parts.append('Outputs:             ||')
        parts.append('    --- Registers:   | ' + cell(fields.get('outputs_registers')))
        parts.append('    --- Flags:       | ' + cell(fields.get('outputs_flags')))
        parts.append('    --- Others:      | ' + cell(fields.get('outputs_others')))

    registers_destroyed = fields.get('registers_destroyed', '').strip()
    if registers_destroyed:
        parts.append('Registers destroyed: | ' + format_registers_destroyed(registers_destroyed))

    ram_used = fields.get('ram_used', '').strip()
    if ram_used:
        parts.append('RAM used:            | ' + ram_used)

    remarks = render_remarks_with_overrides(fields.get('remarks', ''), group_names)
    if remarks:
        parts.append('')
        parts.append(remarks)

    example = render_mixed_section(fields.get('example', ''))
    if example:
        parts.append('')
        parts.append('### Example')
        parts.append('')
        parts.append(example)

    markdown = '\n'.join(parts).rstrip() + '\n'
    markdown = add_monospace_to_markdown(markdown)
    return add_links_to_markdown(markdown, name, routine_names)


# -- Main --------------------------------------------------------------------

def main():
    source_text = read_original_source()
    raw_blocks = split_into_raw_blocks(source_text)

    print('Total source blocks:', len(raw_blocks))

    raw_written, skipped_blocks, routine_names = write_raw_files(raw_blocks)
    print('Raw files written:', raw_written)
    print('Unparseable source blocks skipped during raw export:', skipped_blocks)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    raw_files = sorted(path for path in RAW_OUTPUT_DIR.iterdir() if path.suffix.lower() == '.txt')
    print('Raw files available for markdown conversion:', len(raw_files))

    generated = 0
    preserved = 0
    errors = []

    for raw_file in raw_files:
        name = raw_file.stem
        destination_name = name + '.md'
        if destination_name in PRESERVED:
            preserved += 1
            continue

        try:
            with open(raw_file, encoding='utf-8') as handle:
                raw_block = handle.read()

            parsed = parse_block(normalize_text(raw_block))
            if parsed is None:
                errors.append((name, 'Could not parse raw block'))
                continue

            names_from_block, fields = parsed
            markdown = generate_markdown(name, fields, routine_names, names_from_block)

            with open(OUTPUT_DIR / destination_name, 'w', encoding='utf-8', newline='') as handle:
                handle.write(markdown)
            generated += 1
        except Exception as exc:
            errors.append((name, str(exc)))

    print('Markdown files written:', generated)
    print('Preserved markdown files skipped:', preserved)

    if errors:
        print('Errors:', len(errors))
        for name, message in errors:
            print('  {}: {}'.format(name, message))
    else:
        print('No errors.')


if __name__ == '__main__':
    main()
