"""Convert visible blog headings (h1-h4 under /blog/) to sentence case.

Run from sites/francesandkevin:
  python3 -I ../_tools/blog_sentence_case.py          # preview changes
  python3 -I ../_tools/blog_sentence_case.py --write  # apply
Keeps acronyms, brand/product names, people, places and the job titles the
site capitalises in body copy (Marketing Director, Head of Marketing, ...).
<title>, meta and schema headlines are not touched.
"""
import glob
import re
import sys

KEEP_PHRASES = [
    'Marketing Leadership Programme', 'Leadership Programme', 'Marketing for Business Owners',
    'Chief Marketing Officer', 'Chief Executive', 'Managing Director',
    'Senior Marketing Managers', 'Senior Marketing Manager',
    'Marketing Directors', 'Marketing Director', 'Marketing Managers', 'Marketing Manager',
    'Heads of Marketing', 'Head of Marketing', 'Marketing Executive', 'Marketing Executives',
    'Chartered Marketers', 'Chartered Marketer', 'Chartered Institute of Marketing',
    'Professional Diploma', 'Professional Certificate', 'Search Console', 'Google Analytics',
    'Google Ads', 'Google Business Profile', 'Digital Marketing Institute', 'Frances and Kevin',
    'Frances &amp; Kevin', 'Frances & Kevin', 'James McCracken', 'PR Smith', 'Smart Insights',
    'Apprenticeship Levy', 'Growth and Skills Levy', 'Learning Curve Group', 'Customer Alliance',
    'Frenkel Topping', 'Fractional CMO', 'Performance Max', 'From In-House, In-Demand',
]
KEEP_WORDS = {
    'I', 'UK', 'Google', 'LinkedIn', 'ChatGPT', 'HubSpot', 'Meta', 'Facebook', 'Instagram',
    'TikTok', 'YouTube', 'Excel', 'Canva', 'Mailchimp', 'Microsoft', 'Clarity', 'Stockport',
    'Manchester', 'Cheadle', 'Hulme', 'London', 'England', 'Britain', 'British', 'English',
    'Europe', 'European', 'James', 'McCracken', 'Kevin', 'Frances', 'Smith', 'Porter', 'Kotler',
    'Ansoff', 'Maslow', 'January', 'February', 'March', 'April', 'May', 'June', 'July',
    'August', 'September', 'October', 'November', 'December', 'Monday', 'Tuesday', 'Wednesday',
    'Thursday', 'Friday', 'Saturday', 'Sunday', 'Christmas', 'Gemini', 'Claude', 'Copilot',
    'Perplexity', 'Semrush', 'Ahrefs', 'Salesforce', 'Slack', 'Notion', 'Zoom',
    'Coda', 'Stripe', 'Shopify', 'WordPress', 'Squarespace', 'Wix', 'Netlify', 'Ofqual', 'Ofsted',
}
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’®&-]*")


def keep_word(w):
    core = re.sub(r"(['’]s|®)$", '', w)
    if w in KEEP_WORDS or core in KEEP_WORDS:
        return True
    if any(ch.isdigit() for ch in w):
        return True
    letters = [c for c in w if c.isalpha()]
    # acronyms and camel case: SOSTAC, KPIs, GA4, B2B, LinkedIn
    return sum(1 for c in letters[1:] if c.isupper()) >= 1


def case_word(w, protected_hit):
    if protected_hit:
        return w
    if '-' in w:
        return '-'.join(x if keep_word(x) else x.lower() for x in w.split('-'))
    return w if keep_word(w) else w.lower()


def convert_text(text, state, protected_text):
    """state['first']: no word seen yet; state['prev']: last non-space char before this part."""
    protected = []
    for ph in KEEP_PHRASES:
        for m in re.finditer(re.escape(ph), text):
            protected.append((m.start(), m.end()))
    out, pos = [], 0
    for m in WORD.finditer(text):
        gap = text[pos:m.start()]
        out.append(gap)
        if gap.strip():
            state['prev'] = gap.strip()[-1]
        w = m.group(0)
        hit = any(a <= m.start() < b for a, b in protected)
        if state['first']:
            w = case_word(w, hit)
            w = w[0].upper() + w[1:]
            state['first'] = False
        elif state['prev'] in ':?!.-–—':
            pass  # keep the author's choice after a colon, dash or sentence end
        else:
            w = case_word(w, hit)
        out.append(w)
        state['prev'] = w[-1]
        pos = m.end()
    out.append(text[pos:])
    return ''.join(out)


def convert_heading(inner):
    state = {'first': True, 'prev': ''}
    parts = re.split(r'(<[^>]+>|&[a-z#0-9]+;)', inner)
    res = []
    for p in parts:
        if p.startswith('<'):
            res.append(p)
        elif p.startswith('&'):
            res.append(p)
            if p in ('&amp;',):
                state['prev'] = '&'
        else:
            res.append(convert_text(p, state, None))
    return ''.join(res)


def is_title_case(text):
    words = WORD.findall(text)[1:]
    small = {'a', 'an', 'the', 'and', 'or', 'of', 'to', 'in', 'on', 'for', 'vs', 'at', 'by', 'with'}
    cand = [w for w in words if w.lower() not in small and not keep_word(w)]
    caps = [w for w in cand if w[0].isupper()]
    return len(cand) >= 1 and len(caps) >= 1


def main(write):
    n_files = n_heads = 0
    for f in sorted(glob.glob('blog/**/index.html', recursive=True)):
        s = open(f, encoding='utf-8').read()
        changes = []

        def sub(m):
            inner = m.group(3)
            plain = re.sub(r'<[^>]+>', '', inner)
            if not is_title_case(plain):
                return m.group(0)
            new = convert_heading(inner)
            if new != inner:
                changes.append((re.sub(r'<[^>]+>', '', inner).strip(), re.sub(r'<[^>]+>', '', new).strip()))
            return m.group(1) + new + m.group(4)

        # only outside <script>/<style>
        chunks = re.split(r'(<script.*?</script>|<style.*?</style>)', s, flags=re.S)
        for i, c in enumerate(chunks):
            if not c.startswith(('<script', '<style')):
                chunks[i] = re.sub(r'(<(h[1-4])\b[^>]*>)(.*?)(</\2>)', sub, c, flags=re.S)
        new_s = ''.join(chunks)
        if changes:
            n_files += 1
            n_heads += len(changes)
            if not write:
                for a, b in changes:
                    print(f'{f[5:45]:40} | {a}\n{"":40} > {b}')
            else:
                open(f, 'w', encoding='utf-8').write(new_s)
    print(f'{n_heads} headings in {n_files} files', 'written' if write else '(preview)')


if __name__ == '__main__':
    main('--write' in sys.argv)
