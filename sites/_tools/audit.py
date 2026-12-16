"""Static audit of the Frances & Kevin site. Run from sites/francesandkevin:
python3 -I ../_tools/audit.py"""
import glob, re, os, json, collections
from html.parser import HTMLParser

R = collections.OrderedDict()
def check(name, ok, detail=''):
    R[name] = (ok, detail)

pages = {f: open(f, encoding='utf-8').read() for f in sorted(glob.glob('**/*.html', recursive=True))}
rules = [(l.split()[0], l.split()[1]) for l in open('_redirects') if len(l.split()) >= 2 and not l.startswith('#')]

def exists(path):
    p = path.split('#')[0].split('?')[0].lstrip('/')
    return p == '' or os.path.isfile(p) or os.path.isfile(os.path.join(p, 'index.html'))

def redirected(path):
    path = path.split('?')[0]
    for s, t in rules:
        if (s.endswith('*') and path.startswith(s[:-1])) or s.rstrip('/') == path.rstrip('/'):
            return t
    return None

bad = sorted({(f, h) for f, s in pages.items() for h in re.findall(r'href="(/[^"#?]*)', s) if not exists(h) and not redirected(h)})
check('Internal links resolve', not bad, str(bad[:5]))
badr = [(s, t) for s, t in rules if t.startswith('/') and not t.endswith('404.html') and not exists(t)]
check('Redirect targets exist', not badr, str(badr[:5]))
missing = sorted({(f, u) for f, s in pages.items() for src in re.findall(r'(?:src|srcset)="([^"]+)"', s)
                  for u in [p.strip().split(' ')[0] for p in src.split(',')] if u.startswith('/assets/') and not exists(u)})
check('Images and assets exist', not missing, str(missing[:5]))
jb = [f for f, s in pages.items() for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
      if not (lambda t: (json.loads(t), True))(m.group(1))]  # raises on error

class H(HTMLParser):
    def __init__(s):
        super().__init__(); s.m = {}; s.l = {}; s.t = ''; s.it = False; s.h1 = 0
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == 'meta' and (a.get('name') or a.get('property')): s.m[a.get('name') or a.get('property')] = a.get('content', '')
        if t == 'link' and a.get('rel'): s.l[a['rel']] = a.get('href')
        if t == 'title': s.it = True
        if t == 'h1': s.h1 += 1
    def handle_endtag(s, t):
        if t == 'title': s.it = False
    def handle_data(s, d):
        if s.it: s.t += d

locs = re.findall(r'<loc>(.*?)</loc>', open('sitemap.xml').read())
probs = collections.defaultdict(list)
for f, s in pages.items():
    if f == '404.html' or f.startswith('google'): continue
    h = H(); h.feed(s)
    url = 'https://francesandkevin.co.uk/' + (os.path.dirname(f) + '/' if os.path.dirname(f) else '')
    if 'noindex' in h.m.get('robots', ''):
        if url in locs: probs['noindex page in sitemap'].append(f)
        continue
    if h.l.get('canonical') != url: probs['canonical missing or wrong'].append(f)
    if url not in locs: probs['indexable page not in sitemap'].append(f)
    if h.h1 != 1: probs['not exactly one H1'].append(f)
    d = h.m.get('description', '')
    if not d: probs['no meta description'].append(f)
    if len(h.t.strip()) > 70: probs['title over 70 chars'].append(f)
    if len(d) > 170: probs['description over 170 chars'].append(f)
for k in ['canonical missing or wrong', 'indexable page not in sitemap', 'not exactly one H1', 'no meta description',
          'title over 70 chars', 'description over 170 chars', 'noindex page in sitemap']:
    check('No pages with: ' + k, not probs[k], ', '.join(probs[k][:4]))
check('Sitemap has no dead URLs', all(exists(l.replace('https://francesandkevin.co.uk', '')) for l in locs))
stale = [f for f, s in pages.items() if re.search(r'(?<!\d)(7|8|20) (January|October) 202[67]|2026-10-08|2027-01-07|2027-01-20', s)]
check('No old cohort dates', not stale, str(stale[:4]))
forms = [(f, m.group(0)[:80]) for f, s in pages.items() for m in re.finditer(r'<form\b[^>]*>', s) if 'netlify' not in m.group(0)]
check('All forms registered with Netlify', not forms, str(forms[:3]))
wrong = [f for f, s in pages.items() for m in re.finditer(r'<form\b[^>]*name="(blog-lead-capture|exit-intent)"[^>]*>', s)
         if not re.search(r'action="/(playbook|sostac-template)-download/"', m.group(0))]
check('Playbook/template forms deliver the download', not wrong, str(wrong[:3]))
navs = collections.Counter(re.sub(r'\s+', ' ', m.group(0)) for s in pages.values() for m in [re.search(r'<ul class="nav-links" id="nav-links">.*?</ul>', s, re.S)] if m)
check('One consistent menu', len(navs) == 1, '%d variants' % len(navs))
check('Mobile menu script on every page with a menu', all('fk-nav-v29' in s for s in pages.values() if 'id="hamburger"' in s))
# CPD Certification Service membership suspended Dec 2026: no page may claim F&K courses are accredited.
GEN = {'blog/cpd-marketing-courses-uk/index.html', 'blog/best-cpd-marketing-courses-uk-2026/index.html',
       'blog/is-cpd-accreditation-worth-it-for-marketers/index.html', 'marketing-training-uk/index.html',
       'blog/how-to-build-a-cpd-record-as-a-marketer/index.html', 'blog/marketing-cpd-ideas-senior-marketers/index.html'}
CLAIM = re.compile(r'cpd-badge|>\s*CPD[- ]?accredited\s*<|>CPD</div>|<strong>CPD accredited|CPD Certification Service[^.<]{0,40}(certif|accredit)|14 CPD hours|(receive|get|earn|includ\w*|award\w*) (a |your )?CPD certificate|(Programme|programme|course|Course|Frances and Kevin|F&amp;K)[^.<"]{0,40}(is|are) (fully )?CPD[- ]accredited|CPD[- ]accredited (Marketing|Leadership|marketing director|programme|leadership programme|7-week|seven-week)', re.I)
cpd = [f for f, s in pages.items() if CLAIM.search(s) and not (f in GEN and not re.search(r'cpd-badge|14 CPD hours|Programme is (fully )?CPD', s))]
check('No CPD accreditation claims (membership suspended)', not cpd, str(cpd[:4]))
txt = open('robots.txt').read()
check('robots.txt allows crawling', 'Disallow: /' not in txt and 'Sitemap:' in txt)

fails = 0
for k, (ok, d) in R.items():
    fails += not ok
    print('PASS' if ok else 'FAIL', k, '' if ok else d)
print('\n%d checks, %d failed, %d pages' % (len(R), fails, len(pages)))
