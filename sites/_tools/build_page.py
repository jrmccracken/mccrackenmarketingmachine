# -*- coding: utf-8 -*-
"""Build a content page from the site's standard article template
(blog/what-is-brand-strategy/). Import and call build(); run from sites/francesandkevin."""
import re, json, os, html as H

TEMPLATE = 'blog/what-is-brand-strategy/index.html'
JAMES_ID = 'https://francesandkevin.co.uk/#james-mccracken'

AUTHOR = ('<div class="blog-author"><div class="blog-author-avatar">JM</div><div class="blog-author-info"><h4><a href="/about/" style="color:inherit">James McCracken FCIM</a></h4>'
          '<p>Fractional CMO, Fellow of the Chartered Institute of Marketing and Chair of CIM North West, with more than 20 years in senior marketing roles. '
          'He leads the Marketing Leadership Programme at Frances &amp; Kevin.</p></div></div>')


def faq_html(faqs):
    if not faqs:
        return ''
    return '<h2>Frequently asked questions</h2>\n' + '\n'.join(
        '<h3>%s</h3><p>%s</p>' % (H.escape(q, False), H.escape(a, False)) for q, a in faqs)


def related(items):
    lis = ''.join('<li><a href="%s">%s</a></li>' % (u, H.escape(t, False)) for u, t in items)
    return ('<div style="background:var(--off);border:1.5px solid var(--border);border-radius:12px;padding:22px 26px;margin:36px 0">'
            '<div style="font-size:12px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--mg);margin-bottom:12px">Related reading</div>'
            '<ul style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:8px">%s</ul></div>' % lis)


def cta(title, text, href, label):
    return '<div class="blog-cta"><h3>%s</h3><p>%s</p><a class="btn btn-primary" href="%s">%s</a></div>' % (title, text, href, label)


def sidebar(title, text, href, label):
    return ('<aside class="blog-sidebar"><div class="sidebar-card"><div class="sidebar-card-title">%s</div>'
            '<p style="font-size:14px;color:var(--mid);margin-bottom:16px">%s</p><a class="btn btn-primary btn-full" href="%s">%s</a></div>\n'
            '<div class="sidebar-card" style="margin-top:20px"><div class="sidebar-card-title">Marketing Leadership Readiness Score</div>'
            '<p style="font-size:14px;color:var(--mid);margin-bottom:16px">A free 5-minute assessment for marketers moving into broader leadership roles.</p>'
            '<a class="btn btn-secondary btn-full" href="/marketing-leadership-readiness-score/">Take the Score</a></div></aside>' % (title, text, href, label))


def build(slug, title, og_title, desc, eyebrow, h1, date_iso, date_txt, read, body, faqs, rel, cta_html, side_html,
          schema_type='Article', extra_schema=None, author=True):
    s = open(TEMPLATE, encoding='utf-8').read()
    url = 'https://francesandkevin.co.uk/%s' % slug
    old_url = 'https://francesandkevin.co.uk/blog/what-is-brand-strategy/'
    old_desc = re.search(r'<meta content="([^"]*)" name="description"', s).group(1)
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % H.escape(title, False), s, count=1, flags=re.S)
    s = s.replace('content="%s"' % old_desc, 'content="%s"' % H.escape(desc))
    s = s.replace(old_url, url)
    s = re.sub(r'<meta content="[^"]*" property="og:title"/>', '<meta content="%s" property="og:title"/>' % H.escape(og_title), s)
    s = re.sub(r'<meta content="[^"]*" name="twitter:title"/>', '<meta content="%s" name="twitter:title"/>' % H.escape(og_title), s)
    main = {"@context": "https://schema.org", "@type": schema_type, "headline": h1,
            "author": {"@type": "Person", "@id": JAMES_ID, "name": "James McCracken", "url": "https://francesandkevin.co.uk/about/"},
            "publisher": {"@type": "Organization", "@id": "https://francesandkevin.co.uk/#organization", "name": "Frances and Kevin", "url": "https://francesandkevin.co.uk"},
            "datePublished": date_iso, "dateModified": date_iso, "description": desc, "mainEntityOfPage": url}
    if schema_type not in ('Article', 'BlogPosting'):
        main = {k: v for k, v in main.items() if k not in ('headline', 'author', 'datePublished', 'dateModified')}
        main['name'] = h1; main['url'] = url
    s = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Article".*?</script>',
               lambda m: '<script type="application/ld+json">%s</script>' % json.dumps(main, ensure_ascii=False, separators=(',', ':')), s, count=1, flags=re.S)
    faq_ld = ''
    if faqs:
        faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}, ensure_ascii=False, separators=(',', ':'))
    s = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',
               lambda m: ('<script type="application/ld+json">%s</script>' % faq_ld) if faq_ld else '', s, count=1, flags=re.S)
    if extra_schema:
        s = s.replace('</head>', ''.join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in extra_schema) + '</head>', 1)
    start = s.index('<section class="blog-hero"')
    end = s.index('</aside>', start) + len('</aside>')
    meta = '<span>By <a href="/about/" style="color:inherit">James McCracken FCIM</a></span><span>%s</span><span>%s</span>' % (date_txt, read) if author else ''
    hero = ('<section class="blog-hero" id="main-content" tabindex="-1"><div class="container"><div class="eyebrow">%s</div><h1>%s</h1>'
            '<div class="blog-meta">%s</div></div></section>\n<div class="blog-wrap">\n' % (eyebrow, h1, meta))
    article = '<article class="blog-body">%s\n%s\n%s%s%s</article>\n%s' % (body.strip(), faq_html(faqs), cta_html, related(rel) if rel else '', AUTHOR if author else '', side_html)
    s = s[:start] + hero + article + s[end:]
    os.makedirs(slug, exist_ok=True)
    open(os.path.join(slug, 'index.html'), 'w', encoding='utf-8').write(s)
    print('built', slug, len(re.sub(r'<[^>]+>', ' ', body).split()), 'words')
