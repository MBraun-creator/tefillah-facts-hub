from pathlib import Path
import re
p=Path('index.html')
s=p.read_text(encoding='utf-8')
old='<h1 class="heading">Welcome to ${esc(db.title)}</h1>'
assert s.count(old)==1
s=s.replace(old,'<div><div class="muted" style="font-size:14px;margin-bottom:4px">Version 1.0</div>'+old+'</div>',1)
p.write_text(s,encoding='utf-8')
