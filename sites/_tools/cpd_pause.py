# -*- coding: utf-8 -*-
"""Remove Frances & Kevin CPD accreditation claims while CPD Certification Service
membership is suspended (December 2026). Generic educational content about what
CPD accreditation is stays; only claims that F&K / the MLP is accredited, the
14 CPD hours, and CPD certificates are removed or reworded.
To reinstate later, revert the git commit that ran this script.
Run from sites/francesandkevin:  python3 -I ../_tools/cpd_pause.py"""
import glob, re

# Ordered: specific sentences first, generic adjective removal last.
R = [
 # --- whole sentences / FAQ answers ---------------------------------------
 ('The Marketing Leadership Programme is fully CPD accredited by the CPD Certification Service and counts toward your annual CPD requirement as a marketing professional. You can log the hours as CPD, including towards CIM Chartered Marketer status if you are working towards it.',
  'The programme is not currently CPD accredited. You can still log the hours in your own CPD record, including towards CIM Chartered Marketer status if you are working towards it.'),
 ('The Marketing Leadership Programme is accredited by the CPD Certification Service and participants receive a certificate for 14 CPD hours on completion.',
  'The programme is not currently CPD accredited, but participants can log the 14 hours of live learning in their own CPD record.'),
 ('Participants receive a CPD certificate (14 CPD hours) from the CPD Certification Service on completion.',
  'Participants can log the 14 hours of live learning in their own CPD record.'),
 ('On completion you receive a CPD certificate from the CPD Certification Service, which is a recognised professional development qualification accepted across the marketing industry.',
  'You can log the 14 hours of live learning in your own CPD record.'),
 ('You receive a CPD certificate on completion which counts toward your annual CPD requirement.',
  'You can log the hours in your own CPD record.'),
 ('After completing the programme you receive a CPD Certificate of Completion.',
  'You can log the hours in your own CPD record.'),
 ('CPD Certificate of Completion supplied to all members.', ''),
 ('You leave with a CPD certificate and, more usefully, a clear direction for your career progression.',
  'You leave with a clear direction for your career progression.'),
 ('The CPD certificate from the MLP also counts toward the CPD requirements for Chartered Marketer applications.',
  'The hours can also be logged towards the CPD requirements for Chartered Marketer applications.'),
 ('Frances and Kevin provides a CPD certificate and practical development.', 'Frances and Kevin provides practical development.'),
 ('The Marketing Leadership Programme carries CPD accreditation precisely because it allows participants to fund it through employer L&amp;D budgets and use it toward Chartered Marketer applications, not because the accreditation',
  'The Marketing Leadership Programme is built around what participants need in the role, not because the accreditation'),
 ('The Marketing Leadership Programme at Frances and Kevin carries CPD accreditation.', ''),
 ('Only our Marketing Leadership Programme is CPD accredited.', 'Frances and Kevin courses are not currently CPD accredited.'),
 ('Only the Marketing Leadership Programme is CPD accredited.', 'Frances and Kevin courses are not currently CPD accredited.'),
 ('Of the Frances and Kevin programmes listed, only the Marketing Leadership Programme is CPD accredited.', 'None of the Frances and Kevin programmes listed is currently CPD accredited.'),
 ('The Marketing Leadership Programme is certified by the CPD Certification Service', 'The Marketing Leadership Programme is a seven-week live programme'),
 ('Certified by the CPD Certification Service', 'Seven weeks, live online'),
 ('CPD Certification Service, 14 CPD hours, certificate on completion', '14 hours of live learning'),
 ('CPD Certificate (14 CPD hours, CPD Certification Service)', '14 hours of live learning'),
 ('14 CPD hours - certificate on completion', '14 hours of live learning'),
 ('14 CPD hours · certificate on completion', '14 hours of live learning'),
 ('Yes (CPD Certification Service)', 'Not currently'),
 ('CPD certificate, not a formal qualification', 'Not a formal qualification'),
 ('It is CPD accredited but it is not a formal academic qualification.', 'It is not a formal academic qualification.'),
 ('Both are CPD accredited.', ''),
 ('accredited by the CPD Certification Service (14 CPD hours)', 'not currently CPD accredited'),
 (': seven weeks, live online, maximum 10 learners, accredited by the CPD Certification Service.', ': seven weeks, live online, maximum 10 learners.'),
 ('The Marketing Leadership Programme is CPD accredited and commonly funded by employers as professional development.',
  'The Marketing Leadership Programme is commonly funded by employers as professional development.'),
 ('The Marketing Leadership Programme at Frances and Kevin is CPD accredited and designed to complement',
  'The Marketing Leadership Programme at Frances and Kevin is designed to complement'),
 ('The Marketing Leadership Programme is CPD accredited:', 'The Marketing Leadership Programme:'),
 ('The Marketing Leadership Programme is CPD accredited.', ''),
 ('It is CPD accredited and designed for', 'It is designed for'),
 ('is CPD accredited; check each individual Frances and Kevin programme page for its current accreditation status before recording CPD hours.',
  'is not currently CPD accredited; check each programme page for its current status before recording CPD hours.'),
 ('CPD accredited, and increasingly funded by employers as professional development.', 'Increasingly funded by employers as professional development.'),
 ('That is exactly what we focus on in the CPD-accredited Marketing Leadership Programme', 'That is exactly what we focus on in the Marketing Leadership Programme'),
 ('For senior marketers making the transition to director level, the Frances and Kevin Marketing Leadership Programme is the strongest live CPD-accredited option.',
  'For senior marketers making the transition to director level, the Frances and Kevin Marketing Leadership Programme is a strong live option.'),
 ('The Frances and Kevin Marketing Leadership Programme is the strongest CPD-accredited marketing director course in the UK for senior marketers making the transition to director level.',
  'The Frances and Kevin Marketing Leadership Programme is a live, practitioner-led marketing director course for senior marketers making the transition to director level. It is not currently CPD accredited.'),
 ('this programme offers [reason it is the right choice - live sessions, small cohort, specific output, CPD accreditation]',
  'this programme offers [reason it is the right choice - live sessions, small cohort, specific output]'),
 ('The programme is [name], a [duration] CPD-accredited course', 'The programme is [name], a [duration] course'),
 ("The UK's CPD-Accredited Marketing Director Course and Training Programme", "The UK's Practical Marketing Director Course and Training Programme"),
 ('Senior Marketing Manager preparing for Marketing Director | CPD-accredited development | CIM NW', 'Senior Marketing Manager preparing for Marketing Director | Live leadership development | CIM NW'),
 ('The CPD-accredited alternative to CIM for senior marketers.', 'A practical alternative to CIM for senior marketers.'),
 ("badge:'CPD accredited'", "badge:'Live online'"),
 ('CPD Accredited · Live online', 'Live online'),
 # key-facts row on the MLP page and similar table cells
 ('<dt style="font-weight:700;color:var(--dark)">Accreditation</dt>', '<dt style="font-weight:700;color:var(--dark)">Learning hours</dt>'),
 ('ADJ', None),
 # --- adjectives (skipped on general CPD guides) ---------------------------
 ('CPD-accredited ', ''), ('CPD accredited ', ''), ('Cpd-accredited ', ''),
 (', CPD-accredited,', ','), (', CPD accredited,', ','), (', CPD accredited and', ' and'),
 (' CPD-accredited,', ''), ('CPD-accredited.', ''), ('CPD accredited.', ''),
 ('£799 per place, CPD accredited, pay by invoice.', '£799 per place, pay by invoice.'),
]

GENERIC = {'blog/cpd-marketing-courses-uk/index.html', 'blog/best-cpd-marketing-courses-uk-2026/index.html',
           'blog/is-cpd-accreditation-worth-it-for-marketers/index.html', 'marketing-training-uk/index.html',
           'blog/how-to-build-a-cpd-record-as-a-marketer/index.html', 'blog/marketing-cpd-ideas-senior-marketers/index.html'}

def run():
    changed = {}
    files = glob.glob('**/*.html', recursive=True) + ['llms.txt']
    for f in files:
        s = open(f, encoding='utf-8').read(); o = s
        for a, b in R:
            if a == 'ADJ':
                if f in GENERIC: break
                continue
            s = s.replace(a, b)
        if s != o:
            open(f, 'w', encoding='utf-8').write(s); changed[f] = True
    print('files changed', len(changed))

if __name__ == '__main__':
    run()
