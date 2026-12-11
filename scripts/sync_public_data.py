#!/usr/bin/env python3
"""Collect public GitHub metrics and README artwork; no private data or browser tokens."""
import base64, datetime as dt, json, os, re, urllib.error, urllib.parse as u, urllib.request as q
from pathlib import Path
OWNER = 'bawertl'
API = 'https://api.github.com'
OUT = Path(__file__).resolve().parents[1] / 'data' / 'public.json'
BASE = {'stamp':'2026-12-10T20:40:00Z','download':371,'star':5,'repo':5}

def request(path):
    url=API+path
    headers={'Accept':'application/vnd.github+json','User-Agent':'bawertL-portfolio','X-GitHub-Api-Version':'2022-11-28'}
    if os.getenv('GH_TOKEN'): headers['Authorization']='Bearer '+os.environ['GH_TOKEN']
    with q.urlopen(q.Request(url,headers=headers),timeout=30) as res:
        return json.load(res), res.headers.get('Link','')

def pages(path):
    for i in range(1,101):
        rows, links=request(path+('&' if '?' in path else '?')+f'per_page=100&page={i}')
        if not isinstance(rows,list): raise ValueError('Expected list')
        yield from rows
        if 'rel="next"' not in links: return
    raise ValueError('Pagination limit')

def image_candidates(readme, repo, branch, readme_path):
    root=f'https://raw.githubusercontent.com/{OWNER}/{u.quote(repo,safe="")}/{u.quote(branch,safe="")}/'
    # Use README images in document order. Ignore badges and SVGs.
    candidates=[]
    pattern=r'!\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s)]+))[^)]*\)|<img\b[^>]*?\bsrc\s*=\s*["\']([^"\']+)["\']'
    readme=re.sub(r'```[\s\S]*?```|<!--[\s\S]*?-->','',readme)
    for m in re.finditer(pattern,readme,re.I):
        src=next(x for x in m.groups() if x)
        if src.startswith('//'): continue
        p=u.urlsplit(src)
        if not p.scheme and not p.netloc:
            import posixpath
            rel=posixpath.normpath(posixpath.join(posixpath.dirname(readme_path),u.unquote(p.path))) if not p.path.startswith('/') else posixpath.normpath(u.unquote(p.path).lstrip('/'))
            if rel.startswith('../'): continue
            src=root+u.quote(rel,safe='/')
        elif p.scheme=='https' and p.netloc=='github.com' and p.path.startswith(f'/{OWNER}/{repo}/blob/'):
            src='https://raw.githubusercontent.com'+p.path.replace('/blob/','/',1)
        p=u.urlsplit(src)
        own=p.scheme=='https' and p.netloc=='raw.githubusercontent.com' and p.path.lower().startswith(f'/{OWNER}/{repo}/'.lower())
        attachment=p.scheme=='https' and p.netloc=='github.com' and p.path.startswith('/user-attachments/assets/')
        if not (own or attachment): continue
        if own and not re.search(r'\.(png|jpe?g|webp|gif|avif)$',p.path,re.I): continue
        if re.search(r'badge|shields|visitor|counter',p.path,re.I): continue
        if src not in candidates: candidates.append(src)
        if len(candidates)>=8: break
    return candidates

def main():
    previous=json.loads(OUT.read_text()) if OUT.exists() else {'history':[BASE],'artwork':{}}
    repos=[r for r in pages(f'/users/{OWNER}/repos?type=owner') if not r['private']]
    totals={'download':0,'star':0,'repo':len(repos)}; artwork={}
    for repo in repos:
        name=repo['name']; path=f'/repos/{OWNER}/{u.quote(name,safe="")}'
        totals['star']+=repo['stargazers_count']
        for release in pages(path+'/releases'):
            if not release['draft']: totals['download']+=sum(a['download_count'] for a in release['assets'])
        if name.lower()==f'{OWNER}.github.io': continue
        try:
            readme,_=request(path+'/readme')
            raw=base64.b64decode(readme['content']).decode('utf-8',errors='replace')
            urls=image_candidates(raw,name,repo['default_branch'],readme['path'])
            artwork[name]={'urls':urls,'revision':repo.get('pushed_at','')}
        except urllib.error.HTTPError as e:
            if e.code!=404:
                print(f'Artwork unavailable for {name}: HTTP {e.code}')
                if name in previous.get('artwork',{}): artwork[name]=previous['artwork'][name]
        except (ValueError, KeyError, OSError) as e:
            print(f'Artwork unavailable for {name}: {type(e).__name__}')
            if name in previous.get('artwork',{}): artwork[name]=previous['artwork'][name]
    stamp=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
    history={x['stamp']:x for x in previous['history']}; history[stamp]={'stamp':stamp,**totals}; history[BASE['stamp']]=BASE
    result={'history':sorted(history.values(),key=lambda x:x['stamp']),'artwork':artwork}
    OUT.parent.mkdir(exist_ok=True); OUT.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__': main()
