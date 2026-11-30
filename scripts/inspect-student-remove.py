from pathlib import Path
s=Path('index.html').read_text()
for needle in ["backendFacts","function go(","function action(","function backendFactRows","data-action","function render("]:
 print("NEEDLE",needle)
 start=0
 for i in range(min(s.count(needle), 20 if needle=="backendFacts" else 2)):
  at=s.find(needle,start)
  print(repr(s[max(0,at-180):at+650]))
  start=at+len(needle)
