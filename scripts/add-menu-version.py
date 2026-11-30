from pathlib import Path
p=Path('index.html')
s=p.read_text(encoding='utf-8')
old='>Version 1.0</div>'
assert s.count(old)==1
s=s.replace(old,'>V50 · Last updated November 30, 2026</div>',1)
p.write_text(s,encoding='utf-8')
