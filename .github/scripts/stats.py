from pathlib import Path
import json,subprocess,datetime
def gh(*args):
 return json.loads(subprocess.check_output(['gh','api',*args]))
query="""query { user(login:"AmalBas1") { contributionsCollection { totalCommitContributions contributionCalendar { weeks { contributionDays {date contributionCount} } } } } }"""
def render(data,stars):
 days=[d for w in data['contributionCalendar']['weeks'] for d in w['contributionDays']]
 days.sort(key=lambda d:d['date'])
 run=best=0
 for d in days:
  run=run+1 if d['contributionCount'] else 0
  best=max(best,run)
 recent=days[-84:]
 peak=max([1]+[d['contributionCount'] for d in recent])
 body='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 360"><rect width="1000" height="360" rx="18" fill="#100619"/>'
 def text(x,y,s,size=18,c='#ddbaff'):
  return f'<text x="{x}" y="{y}" fill="{c}" font-family="monospace" font-size="{size}">{s}</text>'
 body+=text(26,38,'07   /   GITHUB ACTIVITY     ·     PAST YEAR (STARS ALL TIME)')
 for i,(key,val) in enumerate([('Commits',data['totalCommitContributions']),('Stars received',stars),('Streak (days)',run),('Best streak',best)]):
  body+=text(26+i*244,99,val,40,'#fff')+text(26+i*244,132,key)
 body+=text(26,186,'DAILY CONTRIBUTIONS   /   LAST 12 WEEKS',16,'#95e5ff')
 for i,d in enumerate(recent):
  h=max(3,int(d['contributionCount']*108/peak))
  body+=f'<rect x="{27+i*11.3}" y="{312-h}" width="8" height="{h}" rx="3" fill="#{("ed9fff" if h>3 else "4b365e")}"/>'
 return body+text(26,342,recent[0]['date'],15)+text(870,342,recent[-1]['date'],15)+'</svg>'
if __name__=='__main__':
 data=gh('graphql','-f','query='+query)['data']['user']['contributionsCollection']
 stars=sum(r['stargazers_count'] for page in gh('--paginate','--slurp','users/AmalBas1/repos?type=owner&per_page=100') for r in page if not r['fork'])
 Path('assets/activity.svg').write_text(render(data,stars))
 p=Path('README.md')
 s=p.read_text()
 if 'snake.svg' not in s:
  p.write_text(s.replace('<img src="./assets/contact.svg"', '<img src="./assets/snake.svg" width="98%" alt="Contribution snake"><br>\\n<img src="./assets/contact.svg"'))
