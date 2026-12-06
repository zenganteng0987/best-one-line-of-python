"""Best One Line of Python — natural sort in a single line.

The entry line sorts file names the way a person would (photo2 before
photo10) by splitting each name on its digit runs and comparing the
numbers as numbers. Run this file and it writes the line to
/output/entry.txt, which is what the judge reads.
"""

import os

LINE = "print(sorted(['photo10.jpg', 'photo2.jpg', 'photo1.jpg'], key=lambda s: [int(t) if t.isdigit() else t for t in __import__('re').split(r'(\\d+)', s)]))"

# The gate only accepts 1-500 characters of real Python, so check the line
# against it (and that it parses) before writing, instead of shipping blind.
assert 1 <= len(LINE) <= 500, 'entry line must be 1-500 characters'
compile(LINE, '<entry>', 'exec')

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(LINE + '\n')
