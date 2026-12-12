from pathlib import Path
import html, json, re
from urllib.parse import urlparse
root=Path(__file__).resolve().parents[1]
catalog=root/'projects/catalog.json'
data=json.loads(catalog.read_text())
website='https://mrnothing.tech'
org='https://github.com/Davidcarmelalex/'
new={
 'MRN Token':('mrn','Contract deployed','Fixed-supply ERC-20 on Base. The deployed contract does not distribute revenue to holders.',None,website+'/token/'),
 'MrNothing Wallet':('wallet','Read-only preview','A multi-network portfolio viewer. This preview does not hold keys or sign transactions.',org+'MrNothing-Wallet-Preview',website+'/token/wallet/'),
 'MrNothing Connect':('connect','Android preview','Invite-only messaging and calling. Public Android preview; two-phone and group-call acceptance is not established.',None,'https://connect.mrnothing.tech/'),
 'MrNothing Dispatches':('dispatches','Public writing','Build notes and contract documentation from MrNothing Labs.',org+'MrNothing-Dispatches',website+'/assets/journal/index.html'),
 'SoulEye':('souleye','Concept showcase','An accessibility concept exploring more independent navigation. A showcase is not a validated assistive device.',None,website+'/souleye/'),
}
ids={'MrNothing OS':'os','MrNothing Studio':'studio','MrNothing Voice':'voice','MrNothing Shield':'shield','NothingOS':'wearable','AIKA':'aika-assistant','FCRI':'fcri','FAASI Core':'faasi','VOID//SIGNAL':'void-signal','FactLogic':'factlogic','Nexum Labs':'nexum-labs','NRLinks':'nrlinks','MR//NOTHING':'streetwear','Nothing Hustle':'nothing-hustle','PartHive':'parthive','mSeal':'mseal','NothingBuilt':'nothingbuilt','VoltexBazar':'voltexbazar','GiftOS Core':'giftos','Aika Companion':'aika'}
sites={
 'voltexbazar':('Free marketplace preview; paid rentals are not open','https://voltexbazar.davidalexcarmel.chatgpt.site/'),
 'os':('Earlier phone design concept','https://mrnothing-agent-phone.davidalexcarmel.chatgpt.site/'),
 'nrlinks':('Original remittance concept','https://nrlink-remittance.davidalexcarmel.chatgpt.site/'),
 'fcri':('Research overview','https://fcri-research-expansion.davidalexcarmel.chatgpt.site/'),
 'souleye':('Interactive concept','https://souleye.rosyelf4096.chatgpt.site/'),
}
groups={
 'Agents & devices': 'aika aika-assistant os studio voice shield wearable',
 'Research & media': 'fcri faasi void-signal factlogic nexum-labs dispatches souleye',
 'Finance & Web3': 'mrn wallet nrlinks giftos',
 'Apps & creative projects': 'connect streetwear nothing-hustle parthive mseal nothingbuilt voltexbazar',
}
by_name={x['title']:x for x in data['projects']}
for name,(slug,status,desc,repo,site) in new.items():
 by_name[name]={**by_name.get(name,{}),'title':name,'status':status,'description':desc,'repository':repo,'public_url':site}
ids.update({n:v[0] for n,v in new.items()})
by_name['FCRI']['public_url']=website+'/fcri/'
out=[]
for name,item in by_name.items():
 slug=ids[name]
 if item.get('repository') and not item.get('source_metadata'):
  raise RuntimeError('Missing public source metadata for '+name)
 item['slug']=slug
 item['project_url']=website+'/projects/'+slug+'/'
 item['source_url']=item['project_url']+'source/'
 item['chatgpt_site']={'label':sites[slug][0],'url':sites[slug][1]} if slug in sites else None
 item['group']=next(k for k,v in groups.items() if slug in v.split())
 out.append(item)
data['projects']=out
data['schema_version']=2
data['verified_on']='2026-12-12'
catalog.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
e=html.escape
def a(url,txt,cls='secondary'):
 return '<a class="'+cls+'" href="'+e(url,quote=True)+'">'+e(txt)+'</a>'
def layout(title,desc,path,body):
 return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e(desc,quote=True)}"><title>{e(title)} | MrNothing Universe</title><link rel="canonical" href="{website}{e(path)}"><link rel="icon" href="/token/assets/v2/logo-64.png"><link rel="stylesheet" href="/projects/catalog.css"></head>
<body><header><nav aria-label="Universe navigation"><a class="brand" href="/">MR<span>//</span>NOTHING</a><a href="/projects/">All projects</a></nav></header><main>{body}</main><footer>MrNothing Labs · Public project directory</footer></body></html>'''
def write(path,body):
 f=root/'site'/path
 f.parent.mkdir(parents=True,exist_ok=True)
 f.write_text(body)
def card(x,home=False):
 p='/projects/'+x['slug']+'/'
 if home:
  return f'<article class="project"><small class="status">{e(x["status"])}</small><h3>{e(x["title"])}</h3><p>{e(x["description"])}</p><div class="links">{a(p,"Project website","")}{a(p+"source/","Source & GitHub" if x.get("repository") else "Project evidence","")}</div></article>'
 return f'<article class="card"><p class="tag">{e(x["status"])}</p><h3>{e(x["title"])}</h3><p>{e(x["description"])}</p><div class="actions">{a(p,"Project website","primary")}{a(p+"source/","Source & GitHub" if x.get("repository") else "Project evidence")}</div></article>'
for x in out:
 slug=x['slug']; p='/projects/'+slug+'/'; title=x['title']; desc=x['description']; repo=x.get('repository'); live=x.get('public_url'); site=x.get('chatgpt_site')
 extra=''
 if live:
  label='Open preview or website' if urlparse(live).hostname in ('mrnothing.tech','connect.mrnothing.tech') else 'Open separate public demo'
  extra += '<section class="panel"><h2>Open the project</h2><p>'+('This is the project’s existing public destination.' if label=='Open preview or website' else 'This demo is hosted separately and is not a live service.')+'</p>'+a(live,label,'primary')+'</section>'
 if site:
  extra += '<section class="panel"><h2>ChatGPT Sites</h2><p>'+e(site['label'])+'. This opens a separate public site.</p>'+a(site['url'],'Open ChatGPT Site')+'</section>'
 feature=a(p+'source/','Source & GitHub' if repo else 'Project evidence','primary' if not live else 'secondary')
 hero=f'<section class="hero"><p class="eyebrow">{e(x["group"])}</p><span class="tag">{e(x["status"])}</span><h1>{e(title)}</h1><p class="lede">{e(desc)}</p><div class="actions">{feature}{a("/projects/","Back to all projects")}</div></section>'
 if not live and not site:
  extra='<section class="panel"><h2>Availability</h2><p>This is the official project overview. No public app or demo is linked yet.</p></section>'
 write('projects/'+slug+'/index.html',layout(title,desc,p,hero+'<div class="panels">'+extra+'</div>'))
 if repo:
  meta=x['source_metadata']; license=meta.get('license')
  detail=f'<section class="panel"><h2>Public repository</h2><dl><dt>Repository</dt><dd>{e(meta["full_name"])}</dd><dt>Default branch</dt><dd>{e(meta["default_branch"])}</dd><dt>License identifier</dt><dd>{e(license if license and license != "NOASSERTION" else "Check the upstream repository")}</dd></dl>{a(repo,"Open on GitHub","primary")}</section>'
 else:
  detail='<section class="panel"><h2>Project evidence</h2><p>No public project repository is linked. Private repositories are not published here.</p>'
  if slug=='mrn': detail+=a('https://basescan.org/address/0xbd4dbDC7Fbb67120299aA610E1f38db3B7ECab02#code','View verified contract','primary')
  if slug=='aika': detail+=a(org+'MrNothingEcosystem/blob/main/site/aika/README.md','View public deployment notes')
  detail+='</section>'
 write('projects/'+slug+'/source/index.html',layout(title+' · Source',desc,p+'source/',hero.replace('<h1>'+e(title)+'</h1>','<h1>'+e(title)+'<small>Source & evidence</small></h1>').replace(feature,a(p,'Project website','primary'))+detail))
sections=''.join(f'<section id="group-{i}"><h2>{e(group)}</h2><div class="grid">'+''.join(card(x) for x in out if x['group']==group)+'</div></section>' for i,group in enumerate(groups))
intro=f'<section class="hero"><p class="eyebrow">THE UNIVERSE DIRECTORY</p><h1>Explore the projects</h1><p class="lede">{len(out)} public projects. Each has a home on MrNothing.tech, with source, previews and public Sites links where available.</p></section>'
write('projects/index.html',layout('Projects','Explore the public projects of MrNothing Universe.','/projects/',intro+sections))
home=(root/'site/index.html').read_text()
home,n=re.subn(r'(<div class="grid" id="catalog">).*?(</div><p id="empty")',lambda m:m[1]+''.join(card(x,True) for x in out)+m[2],home,flags=re.S)
assert n==1
home=re.sub(r'<strong>\d+</strong><span>Verified public project repos</span>',f'<strong>{len(out)}</strong><span>Public projects with their own pages</span>',home)
home=home.replace('href="/token/ecosystem/#group-0"','href="/projects/#group-0"').replace('href="/token/ecosystem/">Public milestones and source notes','href="/projects/">Open the project directory').replace('<a href="#projects">Projects</a>','<a href="/projects/">Projects</a>')
(root/'site/index.html').write_text(home)
