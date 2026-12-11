from pathlib import Path
p = Path('notes.txt')
p.write_text('Hello')
print(p.read_text())
