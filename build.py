from pathlib import Path
import base64,re
root=Path(__file__).resolve().parent
src=root/'dist'
def uri(name):
 p=src/name
 mime={'.svg':'image/svg+xml','.jpg':'image/jpeg','.ttf':'font/ttf'}[p.suffix]
 return 'data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()
css=re.sub(r'url\(([^)]+)\)',lambda m:'url('+uri(m[1])+')',(src/'style.css').read_text())
doc=(src/'index.html').read_text().replace('mark.svg',uri('mark.svg')).replace('<link rel="stylesheet" href="style.css" />','<style>'+css+'</style>')
for name in ['icons','data','app']:
 js=(src/(name+'.js')).read_text().replace('mark.svg',uri('mark.svg'))
 if name=='data':
  for pic in src.glob('*.jpg'):js=js.replace(pic.name,uri(pic.name))
 js=js.replace('</script','<\\/script')
 doc=doc.replace('<script src="'+name+'.js"></script>','<script>\n'+js+'\n</script>')
for role,uid in [('Patient',11),('Doctor',1),('Technical',91),('Reception',92)]:
 html=doc.replace('Number(sessionStorage.uid) || 11',str(uid)).replace('Modera |','Modera · '+role+' |')
 assert 'let u = '+str(uid)+',' in html
 (root/(role+'.html')).write_text(html)
