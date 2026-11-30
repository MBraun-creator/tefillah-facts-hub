from pathlib import Path
p=Path('index.html')
s=p.read_text(encoding='utf-8')
s=s.replace(">Version 1.0</div>",">V50 · Last updated November 30, 2026</div>")
assert "V50 · Last updated November 30, 2026" in s
assert "title:'Jerusalem Tefillah'" in s
s=s.replace("title:'Jerusalem Tefillah'","title:'Ani Tefila'",1)
needle="catch{db=defaults()}"
assert s.count(needle)==1
s=s.replace(needle,needle+";if(db.title==='Jerusalem Tefillah')db.title='Ani Tefila';",1)
p.write_text(s,encoding='utf-8')
