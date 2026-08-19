#!/usr/bin/env node
/**
 * List local markdown issues under this folder.
 *
 * Usage (from repo root):
 *   npm run list-issues
 *   npm run list-issues -- --resolved
 *   npm run list-issues -- --format md
 *   npm run list-issues -- --format json --feature site-content-expansion
 *
 * Direct:
 *   node .agents/issues/list-issues.mjs [-r] [-f table|md|json] [--feature <slug>]
 *
 * Scans only numbered tickets: <feature>/issues/<NN>-<slug>.md
 * (skips map.md, parking-lot.md, research notes, and this script).
 */

import { readdir, readFile } from 'node:fs/promises';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { Command } from 'commander';
import { Table } from 'console-table-printer';

// ---------------------------------------------------------------------------
// Paths and tunables — edit these if the tracker layout or colours change
// ---------------------------------------------------------------------------

/** Folder that contains this script: `.agents/issues/` */
const ISSUES_ROOT = dirname(fileURLToPath(import.meta.url));

/** Ticket files look like `01-short-slug.md` inside each feature's `issues/` dir. */
const TICKET_FILENAME = /^(\d+)-.+\.md$/;

/**
 * Console row colours (blocked wins over ready-for-human):
 *   red   — still waiting on a blocker that is not Status: resolved
 *   green — Status: ready-for-human
 *   none  — everything else (plain unblocked tickets)
 */
const COLOR_BLOCKED = 'red';
const COLOR_READY_FOR_HUMAN = 'green';

/** Wrap long cells in the console table so the terminal stays readable. */
const COLUMN_MAX_LEN = {
  title: 40,
  summary: 70,
};

const VALID_FORMATS = ['table', 'md', 'markdown', 'json'];

// ---------------------------------------------------------------------------
// CLI
// ---------------------------------------------------------------------------

const program = new Command();

program
  .name('list-issues')
  .description('Dump a table of local markdown issues under .agents/issues/')
  .option(
    '-f, --format <format>',
    'output format: table (colored console), md, or json',
    'table',
  )
  .option(
    '-r, --resolved',
    'include tickets with Status: resolved (hidden by default)',
    false,
  )
  .option(
    '--feature <slug>',
    'only this feature folder (e.g. site-content-expansion)',
  )
  .parse();

const opts = program.opts();

if (!VALID_FORMATS.includes(opts.format)) {
  console.error(
    `Unknown --format "${opts.format}". Use table, md, or json.`,
  );
  process.exit(1);
}

// Normalise aliases so the rest of the script only sees table | md | json.
const format = opts.format === 'markdown' ? 'md' : opts.format;

// ---------------------------------------------------------------------------
// Scan + parse
// ---------------------------------------------------------------------------

/**
 * Feature folders are immediate subdirectories of ISSUES_ROOT that contain
 * an `issues/` directory. Sorted alphabetically so output order is stable.
 */
async function listFeatureDirs() {
  const entries = await readdir(ISSUES_ROOT, { withFileTypes: true });
  const names = entries
    .filter((e) => e.isDirectory())
    .map((e) => e.name)
    .sort((a, b) => a.localeCompare(b));

  if (opts.feature) {
    if (!names.includes(opts.feature)) {
      console.error(
        `No feature folder named "${opts.feature}". Found: ${
          names.join(', ') || '(none)'
        }`,
      );
      process.exit(1);
    }
    return [opts.feature];
  }

  return names;
}

/**
 * Read every numbered ticket in `<feature>/issues/`.
 * Returns [] if that folder is missing (feature has no tickets yet).
 */
async function loadTickets(feature) {
  const dir = join(ISSUES_ROOT, feature, 'issues');
  let names;
  try {
    names = await readdir(dir);
  } catch (err) {
    if (err && err.code === 'ENOENT') return [];
    throw err;
  }

  const tickets = [];
  for (const name of names) {
    const match = name.match(TICKET_FILENAME);
    if (!match) continue;
    const number = Number.parseInt(match[1], 10);
    const text = await readFile(join(dir, name), 'utf8');
    tickets.push(parseTicket(feature, number, name, text));
  }
  return tickets;
}

/**
 * Pull the fields we display out of one ticket file.
 *
 * Expected shape (see `.agents/issue-tracker.md`):
 *
 *   # Short title
 *
 *   Type: grilling
 *   Status: open
 *   Blocked by: 01, 07
 *
 *   ## Question
 *
 *   First paragraph is the summary.
 */
function parseTicket(feature, number, filename, text) {
  return {
    feature,
    number,
    filename,
    type: matchField(text, 'Type') ?? '',
    status: matchField(text, 'Status') ?? '',
    title: matchHeading(text) ?? filename,
    summary: matchSummary(text),
    blockedBy: parseBlockedBy(matchField(text, 'Blocked by')),
  };
}

/** First `Key: value` line (case-insensitive key). Value may be empty. */
function matchField(text, key) {
  const re = new RegExp(`^${escapeRegExp(key)}:\\s*(.*)$`, 'im');
  const m = text.match(re);
  return m ? m[1].trim() : null;
}

/** First ATX H1 (`# title`). */
function matchHeading(text) {
  const m = text.match(/^#\s+(.+)$/m);
  return m ? m[1].trim() : null;
}

/**
 * First paragraph after a `## Question` heading: skip blank lines, then
 * take text until the next blank line or the next heading.
 */
function matchSummary(text) {
  const heading = text.match(/^##\s+Question\s*$/im);
  if (!heading || heading.index === undefined) return '';

  const after = text.slice(heading.index + heading[0].length);
  const lines = after.split(/\r?\n/);

  // Drop the leftover newline from the heading line, then leading blanks.
  let i = 0;
  while (i < lines.length && lines[i].trim() === '') i += 1;

  const para = [];
  while (i < lines.length) {
    const line = lines[i];
    if (line.trim() === '') break;
    if (/^#{1,6}\s/.test(line)) break;
    para.push(line.trim());
    i += 1;
  }

  return para.join(' ').trim();
}

/** `01, 07` / `1,7` / empty → number array. Drops junk tokens. */
function parseBlockedBy(raw) {
  if (!raw) return [];
  return raw
    .split(',')
    .map((s) => s.trim())
    .filter(Boolean)
    .map((s) => Number.parseInt(s, 10))
    .filter((n) => Number.isFinite(n));
}

function escapeRegExp(s) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function isResolved(ticket) {
  return ticket.status.trim().toLowerCase() === 'resolved';
}

// ---------------------------------------------------------------------------
// Sort
// ---------------------------------------------------------------------------

/**
 * Sort by ticket number. A blocked ticket is only ever bumped *down* so it
 * sits after every blocker still in this list — never pulled up to sit
 * beside a lower-numbered blocker.
 *
 * Example: 11 blocked by 7 stays after 8/9/10 (already after 7).
 *          10 blocked by 15 moves to after 15 (it was above 15).
 *
 * Only blockers that are *in this list* count. Resolved tickets that were
 * filtered out are treated as already done.
 *
 * How it is done:
 *  1. Start in ticket-number order.
 *  2. While any ticket sits at or above one of its in-list blockers, move
 *     it to just after whichever of those blockers is currently last.
 *  3. If that loop cannot settle, there is a Blocked-by cycle: warn and
 *     leave remaining tickets where they are.
 */
function sortTickets(tickets) {
  const byNumber = new Map(tickets.map((t) => [t.number, t]));

  const blockersOf = new Map();
  for (const t of tickets) {
    blockersOf.set(
      t.number,
      t.blockedBy.filter((n) => byNumber.has(n)),
    );
  }

  const result = [...tickets].sort((a, b) => a.number - b.number);

  // Worst case each ticket walks past every other ticket once.
  const maxPasses = result.length * result.length + 1;
  let pass = 0;
  let moved = true;

  while (moved) {
    moved = false;
    pass += 1;
    if (pass > maxPasses) {
      console.error(
        'Warning: Blocked-by cycle (or missing tickets); left remaining tickets in place.',
      );
      break;
    }

    for (const t of result.slice()) {
      const blockers = blockersOf.get(t.number);
      if (!blockers.length) continue;

      const idx = result.findIndex((row) => row.number === t.number);
      const lastBlockerIdx = Math.max(
        ...blockers.map((n) => result.findIndex((row) => row.number === n)),
      );

      // Already below every blocker — leave it. Do not pull it up.
      if (idx > lastBlockerIdx) continue;

      result.splice(idx, 1);
      const insertAfter =
        idx < lastBlockerIdx ? lastBlockerIdx - 1 : lastBlockerIdx;
      result.splice(insertAfter + 1, 0, t);
      moved = true;
    }
  }

  return result;
}

// ---------------------------------------------------------------------------
// Renderers
// ---------------------------------------------------------------------------

function displayBlockedBy(ticket) {
  return ticket.blockedBy.join(', ');
}

/** True if any listed blocker is missing or not yet resolved. */
function isStillBlocked(ticket, resolvedNumbers) {
  return ticket.blockedBy.some((n) => !resolvedNumbers.has(n));
}

function colorFor(ticket, resolvedNumbers) {
  if (isStillBlocked(ticket, resolvedNumbers)) return COLOR_BLOCKED;
  if (ticket.status.trim().toLowerCase() === 'ready-for-human') {
    return COLOR_READY_FOR_HUMAN;
  }
  return null;
}

function printConsoleTables(groups) {
  for (const { feature, issues, resolvedNumbers } of groups) {
    const table = new Table({
      title: feature,
      columns: [
        { name: 'number', title: 'Issue #', alignment: 'left' },
        { name: 'type', title: 'Type', alignment: 'left' },
        { name: 'status', title: 'Status', alignment: 'left' },
        {
          name: 'title',
          title: 'Short title',
          alignment: 'left',
          maxLen: COLUMN_MAX_LEN.title,
        },
        {
          name: 'summary',
          title: 'Summary',
          alignment: 'left',
          maxLen: COLUMN_MAX_LEN.summary,
        },
        { name: 'blockedBy', title: 'Blocked by', alignment: 'left' },
      ],
    });

    for (const t of issues) {
      const row = {
        number: t.number,
        type: t.type,
        status: t.status,
        title: t.title,
        summary: t.summary,
        blockedBy: displayBlockedBy(t),
      };
      const color = colorFor(t, resolvedNumbers);
      if (color) table.addRow(row, { color });
      else table.addRow(row);
    }

    table.printTable();
  }
}

function escapeMdCell(value) {
  return String(value).replace(/\|/g, '\\|').replace(/\r?\n/g, ' ');
}

function printMarkdownTables(groups) {
  const chunks = [];
  for (const { feature, issues } of groups) {
    const rows = [
      `## ${feature}`,
      '',
      '| Issue # | Type | Status | Short title | Summary | Blocked by |',
      '| --- | --- | --- | --- | --- | --- |',
    ];
    for (const t of issues) {
      rows.push(
        `| ${t.number} | ${escapeMdCell(t.type)} | ${escapeMdCell(t.status)} | ${escapeMdCell(t.title)} | ${escapeMdCell(t.summary)} | ${escapeMdCell(displayBlockedBy(t))} |`,
      );
    }
    chunks.push(rows.join('\n'));
  }
  console.log(chunks.join('\n\n'));
}

function printJson(groups) {
  const payload = groups.map(({ feature, issues }) => ({
    feature,
    issues: issues.map((t) => ({
      number: t.number,
      type: t.type,
      status: t.status,
      title: t.title,
      summary: t.summary,
      blockedBy: t.blockedBy,
    })),
  }));
  console.log(JSON.stringify(payload, null, 2));
}

// ---------------------------------------------------------------------------
// Main
// ---------------------------------------------------------------------------

const features = await listFeatureDirs();
const groups = [];

for (const feature of features) {
  const allTickets = await loadTickets(feature);
  const resolvedNumbers = new Set(
    allTickets.filter(isResolved).map((t) => t.number),
  );
  let tickets = allTickets;
  if (!opts.resolved) {
    tickets = tickets.filter((t) => !isResolved(t));
  }
  groups.push({
    feature,
    issues: sortTickets(tickets),
    resolvedNumbers,
  });
}

const empty = groups.every((g) => g.issues.length === 0);
if (empty) {
  const hint = opts.resolved
    ? 'No numbered tickets found.'
    : 'No open tickets (pass --resolved to include resolved ones).';
  console.error(hint);
  process.exit(0);
}

if (format === 'json') printJson(groups);
else if (format === 'md') printMarkdownTables(groups);
else printConsoleTables(groups);
