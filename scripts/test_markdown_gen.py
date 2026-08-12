#!/usr/bin/env python3
"""Test markdown generation for a single routine."""

import sys
sys.path.insert(0, r'j:\Dropbox\Dev\Coding for TI84')

from generate_routine_docs_v2 import *

# Test with one routine
source_file = r'j:\Dropbox\Dev\Coding for TI84\source-material\83psysroutines.txt'

content = read_source_file(source_file)
routines = split_into_routines(content)

# Test multiple routines
test_routines = ['ClrLCD', 'DispHL', 'EraseEOL']

for routine_name in test_routines:
    if routine_name in routines:
        info = extract_structured_info(routine_name, routines[routine_name])
        markdown = generate_markdown(info)
        print(f"\n\n========== {routine_name} ==========\n")
        print(markdown)
    else:
        print(f"Routine {routine_name} not found")

print("\n\n=== Testing Complete ===")

