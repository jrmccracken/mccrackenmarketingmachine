"""Switch francesandkevin.co.uk to Geist (+ Geist Mono for small labels).

Run from sites/francesandkevin:  python3 -I ../_tools/font_geist.py
Idempotent. Rewrites Google Fonts links, literal font names, drops serif
italics, writes assets/type.css and links it last in every page <head>.
"""
import glob
import re

FONT_URL = 'https://fonts.googleapis.com/css2?family=Geist:wght@400..800&family=Geist+Mono:wght@400..600&display=swap'

LABELS = ('.eyebrow,.hero-eyebrow,.v24-eyebrow,.section-eyebrow,.hub-card-eyebrow,.assess-kicker,'
          '.course-badge,.course-tag,.blog-cat,.book-tag,.tag,.chapter-tag,.guide-badge,.cred-pill,'
          '.week-num,.t-now,.cover-label,.cover-series,.pathway-label')

HEAD1 = ('h1,.hero-h1,.hero-h1-new,.page-hero h1,.blog-hero h1,.assess-hero h1,.guide-h1,.v24-hero h1,'
         '.co-h1,.conf-title,.cover-title')
HEAD2 = 'h2,h2.sh,.sh,.section-title,.who-title,.bottom-cta h2,.final-cta h2,.playbook-inner h2'


def disp_selectors(pages):
    sels = set()
    for s in pages.values():
        for st in re.findall(r'<style[^>]*>(.*?)</style>', s, re.S):
            st = re.sub(r'/\*.*?\*/', '', st, flags=re.S)
            for sel, body in re.findall(r'([^{}@]+)\{([^{}]*)\}', st):
                if 'var(--disp)' in body:
                    for x in sel.split(','):
                        x = x.strip()
                        if x and ':after' not in x and ':before' not in x:
                            sels.add(x)
    return sorted(sels)


def css(disp):
    return f"""/* Type system: Geist. Loaded last so it wins over older per-page rules. */
:root{{--disp:'Geist',system-ui,-apple-system,'Segoe UI',sans-serif;--body:'Geist',system-ui,-apple-system,'Segoe UI',sans-serif;--serif:'Geist',system-ui,-apple-system,'Segoe UI',sans-serif;--mono:'Geist Mono',ui-monospace,SFMono-Regular,Menlo,monospace}}
body{{font-family:var(--body);-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;font-feature-settings:'ss01' on}}
{','.join(disp)},[style*="var(--disp)"]{{text-transform:none!important;letter-spacing:-.02em!important}}
{HEAD1}{{text-transform:none!important;font-weight:700!important;letter-spacing:-.04em!important;line-height:1.04!important}}
{HEAD2}{{text-transform:none!important;font-weight:700!important;letter-spacing:-.03em!important;line-height:1.1!important}}
h3,h4{{text-transform:none!important;font-weight:600;letter-spacing:-.015em}}
.disp{{line-height:1.05}}
.serif,.cred-name,.book-title,.pull-text,.cover-title em,[style*="var(--serif)"]{{font-style:normal!important}}
.pull-text{{font-weight:500;letter-spacing:-.015em}}
{LABELS}{{font-family:var(--mono)!important;letter-spacing:.04em!important;font-weight:500!important}}
.footer-col h3,.footer-col h4{{text-transform:uppercase!important;font-family:var(--mono)!important;letter-spacing:.06em!important;font-weight:500!important}}
@media(max-width:640px){{h2.sh{{letter-spacing:-.025em!important}}h1,.hero-h1,.hero-h1-new,.page-hero h1,.blog-hero h1,.assess-hero h1,.guide-h1,.v24-hero h1{{font-size:clamp(34px,10.5vw,46px)!important}}}}
"""


def main():
    files = glob.glob('**/*.html', recursive=True)
    pages = {f: open(f, encoding='utf-8').read() for f in files}
    open('assets/type.css', 'w').write(css(disp_selectors(pages)))
    changed = 0
    for f, s in pages.items():
        o = s
        # Google Fonts stylesheet links
        s = re.sub(r'https://fonts\.googleapis\.com/css2\?[^"\']+',
                   lambda m: FONT_URL.replace('&', '&amp;') if '&amp;' in m.group(0) else FONT_URL, s)
        # serif italics in inline styles
        s = re.sub(r'style="([^"]*)"',
                   lambda m: 'style="%s"' % (re.sub(r'font-style:\s*italic;?', '', m.group(1))
                                             if ('DM Serif Display' in m.group(1) or 'var(--serif)' in m.group(1))
                                             else m.group(1)), s)
        # literal family names
        s = re.sub(r"""['"]DM Serif Display['"]\s*,\s*serif""", "'Geist',sans-serif", s)
        s = re.sub(r"""['"]?(DM Sans|Manrope|Bebas Neue|DM Serif Display)['"]?(?=\s*[,;)"}])""", "'Geist'", s)
        # shared stylesheet, last in <head>
        if '/assets/type.css' not in s and '</head>' in s:
            s = s.replace('</head>', '<link rel="stylesheet" href="/assets/type.css">\n</head>', 1)
        if s != o:
            open(f, 'w', encoding='utf-8').write(s)
            changed += 1
    print('pages changed:', changed, 'of', len(files))


if __name__ == '__main__':
    main()
