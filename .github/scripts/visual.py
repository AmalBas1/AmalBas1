import re,xml.etree.ElementTree as E
from pathlib import Path
def svg(name,h,body):
 Path('assets/'+name+'.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 {h}"><rect width="1000" height="{h}" rx="20" fill="#100619"/>{body}</svg>')
def label(x,y,t,c='#d6bdff',z=19):
 return f'<text x="{x}" y="{y}" font-size="{z}" font-family="monospace" fill="{c}">{t}</text>'
s=Path('assets/snake.svg').read_text()
levels=dict(re.findall(r'\.c\.(c\d+)\{fill:var\(--c(\d)\)',s))
blocks=[]
for rect in E.fromstring(s).findall('{*}rect'):
 cls=rect.get('class','').split()
 if not cls or cls[0]!='c':continue
 x,y=int(rect.get('x'))//16,int(rect.get('y'))//16
 blocks.append((y,x,int(levels.get(cls[-1],0))))
assert len(blocks)>300 and max(v for y,x,v in blocks)>0
body=label(32,44,'CONTRIBUTIONS   /   52 WEEKS + CURRENT WEEK')+label(32,79,'Height represents activity level, from 0 to 4.','#91e5ff',17)
for y,x,v in sorted(blocks):
 a=100+x*16-y*12;b=165+x*.75+y*12;h=4+v*16
 top=['#372445','#864acc','#aa7bff','#f792dc','#9cf8ff'][v]
 body+=f'<g transform="translate({a} {b-h})"><path d="M0 0 l15 1 -10 10 -15 -1Z" fill="{top}"/><path d="M-10 10l15 1v{h}l-15 -1Z" fill="{top}" opacity=".64"/><path d="M5 11l10 -10v{h}l-10 10Z" fill="{top}" opacity=".35"/></g>'
svg('skyline',321,body)
if __name__=='__main__':
 from stats import gh
 from collections import Counter
 c=Counter()
 for n in ['clinique-pro','clinique-pro-front','LogiTrack','logitrack-frontend','HealthCare-','healthcare_frontend','Parking_intelligent','School_management','weather-app']:
  c.update(gh('repos/AmalBas1/'+n+'/languages'))
 total=sum(c.values())
 body=label(30,42,'LANGUAGES   /   CODE BYTES IN 9 FEATURED REPOSITORIES')
 for i,(name,v) in enumerate(c.most_common(5)):
  y=85+i*40
  body+=label(30,y,name)+f'<rect x="240" y="{y-16}" width="{620*v/total}" height="16" rx="8" fill="#cb95ff"/>'+label(880,y,f'{100*v/total:.1f}%')
 svg('languages',285,body)
