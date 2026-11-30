# -*- coding: utf-8 -*-
"""Authority pages added November 2026: apprenticeship funding guide and About page.
Run from sites/francesandkevin:  python3 -I ../_tools/pages_dec2026.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from build_page import build, cta, sidebar, JAMES_ID

D_ISO, D_TXT = '2026-11-30', '30 November 2026'

# ------------------------------------------------------------- apprenticeship funding guide
build('blog/apprenticeship-levy-changes-marketing-leadership/',
  'Apprenticeship Levy Changes 2026: Marketing Leadership Training',
  'Apprenticeship Levy Changes 2026: What They Mean for Marketing Leadership Development',
  'How the 2026 apprenticeship funding changes affect leadership development for senior marketers, and the options employers have now Level 7 levy funding has gone for most staff.',
  'Employer Funding', 'Apprenticeship Funding Changes in 2026: What They Mean for Marketing Leadership Development', D_ISO, D_TXT, '5 min read',
  '''
<p><strong>From January 2026, employers in England can no longer use the apprenticeship levy to fund most Level 7 apprenticeships for new learners aged 22 and over. That includes the Senior Leader apprenticeship, which many organisations used for management and leadership development. If you were planning to develop a senior marketer that way, you now need another route.</strong></p>
<p>This guide explains what has changed, what has not, and the practical options for developing marketing leaders. Funding rules change, so check the current position with the Department for Education or Skills England before making a decision.</p>

<h2>What has changed</h2>
<ul>
<li><strong>Level 7 apprenticeships:</strong> levy funding has been withdrawn for new learners aged 22 and over from January 2026. Existing apprentices continue to be funded, and new learners under 22 can still be funded. Employers who want to continue with Level 7 apprenticeships for older staff now pay for them themselves.</li>
<li><strong>Apprenticeship units:</strong> from April 2026 the government introduced shorter, levy-funded &ldquo;apprenticeship units&rdquo; drawn from existing apprenticeship standards, in selected priority areas. The list of available units, their levels and funding limits is published by Skills England.</li>
<li><strong>The wider levy:</strong> the government is reshaping the apprenticeship levy into a broader Growth and Skills Levy. Details are still being set out, so check current guidance before planning around it.</li>
</ul>

<h2>What has not changed</h2>
<p>The Level 7 change does not affect marketing apprenticeships at lower levels, which remain eligible for levy funding under the normal rules. These suit people early in their marketing career or moving into marketing, rather than experienced managers preparing for director roles.</p>

<h2>Why this matters for marketing leadership</h2>
<p>The Senior Leader apprenticeship was one of the few levy-funded routes for developing people already in management roles. Marketing Managers and Heads of Marketing preparing for director-level responsibility are usually over 22, so for most of them that route has closed. At the same time, the skills those roles need have not changed: commercial judgement, leading a team, influencing the board and, increasingly, leading marketing through AI-driven change.</p>

<h2>Options for employers now</h2>
<ol>
<li><strong>Fund development from your L&amp;D or CPD budget.</strong> Short, focused programmes cost far less than a Level 7 apprenticeship and can be completed in weeks rather than years.</li>
<li><strong>Check whether an apprenticeship unit fits.</strong> If Skills England lists a unit that matches the skills you need, it may be levy-fundable. Units are short and specific, so they work best for a defined skills gap.</li>
<li><strong>Use lower-level apprenticeships for earlier-career staff</strong> and focus your own budget on the people closest to senior roles.</li>
<li><strong>Run development in-house</strong> if you have several people at a similar stage, so the content is built around your organisation.</li>
</ol>

<h2>Where the Marketing Leadership Programme fits</h2>
<p>The <a href="/marketing-course-for-professionals/">Marketing Leadership Programme</a> is not an apprenticeship and cannot be paid for from the levy. It is a seven-week, live online, CPD-accredited programme for Senior Marketing Managers and Heads of Marketing preparing for director-level roles, costing £799 per place. Most organisations fund it from their L&amp;D or professional development budget. Our <a href="/employer-funded-marketing-training/">employer funding page</a> covers learning outcomes, how to measure return and how to pay by invoice.</p>

<h2>Sources</h2>
<ul>
<li>FE Week: <a href="https://feweek.co.uk/level-7-apprenticeship-funding-to-be-axed-from-january-2026" rel="noopener" target="_blank">Level 7 apprenticeship funding to be axed from January 2026</a></li>
<li>Prospects: <a href="https://prospects.ac.uk/the-topic/level-7-apprenticeships-funding-cuts-explained" rel="noopener" target="_blank">Level 7 apprenticeships: funding cuts explained</a></li>
<li>Skills England: <a href="https://www.gov.uk/government/organisations/skills-england" rel="noopener" target="_blank">current apprenticeship and unit information</a></li>
</ul>
''',
  [('Can the apprenticeship levy still fund Level 7 apprenticeships?', 'From January 2026, levy funding for most Level 7 apprenticeships is no longer available for new learners aged 22 and over. Existing apprentices and new learners under 22 can still be funded.'),
   ('Is the Senior Leader apprenticeship still funded?', 'For new learners aged 22 and over, levy funding for the Level 7 Senior Leader apprenticeship was withdrawn from January 2026. Employers can still offer it but must pay for it themselves.'),
   ('What are apprenticeship units?', 'Apprenticeship units are shorter, levy-funded courses drawn from existing apprenticeship standards, introduced from April 2026 in selected priority areas. Skills England publishes the list of available units.'),
   ('Can the levy pay for the Marketing Leadership Programme?', 'No. The Marketing Leadership Programme is not an apprenticeship. Most employers fund it from their L&D or professional development budget, and it can be paid by invoice.'),
   ('How can employers fund leadership development for senior marketers now?', 'Most use L&D or CPD budgets for short programmes, check whether a levy-funded apprenticeship unit fits a specific skills gap, or run development in-house for several people at once.')],
  [('/employer-funded-marketing-training/', 'Employer-Funded Marketing Leadership Training'), ('/blog/how-to-get-employer-to-pay-for-marketing-course/', 'How to Get Your Employer to Pay for Your Marketing Course'), ('/blog/frances-and-kevin-vs-cim-which-marketing-course/', 'CIM Alternatives UK')],
  cta('Developing a senior marketer?', 'The CPD-accredited Marketing Leadership Programme costs £799 per place and can be paid by invoice. Seven weeks, live online, starts 21 January 2027.', '/employer-funded-marketing-training/#employers', 'See the employer options'),
  sidebar('Employer funding', '£799 per place, CPD accredited, pay by invoice. Outcomes and ROI for L&amp;D teams.', '/employer-funded-marketing-training/#employers', 'Employer information'))

# ------------------------------------------------------------- About page
PERSON = {"@context": "https://schema.org", "@type": "Person", "@id": JAMES_ID, "name": "James McCracken",
          "honorificSuffix": "FCIM", "jobTitle": "Programme Director, Frances and Kevin; Fractional CMO",
          "url": "https://francesandkevin.co.uk/about/", "image": "https://francesandkevin.co.uk/assets/james.webp",
          "worksFor": [{"@id": "https://francesandkevin.co.uk/#organization"},
                       {"@type": "Organization", "name": "McCracken Marketing", "url": "https://mccrackenmarketing.co.uk/"}],
          "memberOf": {"@type": "Organization", "name": "Chartered Institute of Marketing", "url": "https://www.cim.co.uk/"},
          "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "Fellow of the Chartered Institute of Marketing (FCIM)",
                             "credentialCategory": "Professional membership", "recognizedBy": {"@type": "Organization", "name": "Chartered Institute of Marketing"}}],
          "knowsAbout": ["Marketing leadership", "Marketing strategy", "SOSTAC planning", "Fractional CMO", "Marketing careers", "Commercial marketing", "AI in marketing"],
          "sameAs": ["https://mccrackenmarketing.co.uk/", "https://www.linkedin.com/in/james-mccracken-fcim-12a72b14/"]}
build('about/',
  'About James McCracken FCIM | Frances & Kevin',
  'About Frances & Kevin and James McCracken FCIM',
  'About Frances & Kevin and programme director James McCracken FCIM: Fractional CMO, Chair of CIM North West, with 20+ years in senior marketing roles.',
  'About', 'About Frances &amp; Kevin', D_ISO, D_TXT, '',
  '''
<figure style="margin:0 0 28px"><img src="/assets/james-presenting-1600.webp" srcset="/assets/james-presenting-800.webp 800w, /assets/james-presenting-1600.webp 1600w" sizes="(max-width: 800px) 100vw, 740px" alt="James McCracken FCIM presenting to a group of marketers" width="1600" height="900" loading="eager" style="width:100%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:13px;color:var(--light);margin-top:8px">James McCracken FCIM leading a live workshop.</figcaption></figure>
<p><strong>Frances &amp; Kevin provides practical, live marketing training for experienced marketers moving into leadership, and for business owners who want a clear marketing plan. Every programme is led by James McCracken FCIM, a practising Fractional CMO.</strong></p>

<h2>James McCracken FCIM</h2>
<p>James has more than 20 years of senior marketing leadership across education, property, SaaS and professional services. He moved from employed Marketing Director to fractional work and now works as a Fractional CMO through <a href="https://mccrackenmarketing.co.uk/">McCracken Marketing</a>, alongside his role as Programme Director at Frances &amp; Kevin. You can <a href="https://www.linkedin.com/in/james-mccracken-fcim-12a72b14/" rel="noopener" target="_blank">connect with James on LinkedIn</a>.</p>
<ul>
<li><strong>Fellow of the Chartered Institute of Marketing (FCIM).</strong></li>
<li><strong>Chair of CIM North West.</strong></li>
<li><strong>Practising Fractional CMO</strong>, so the programmes draw on current leadership work, not past experience alone.</li>
<li><strong>Authorised SOSTAC® trainer</strong>, delivering the SOSTAC® Masterclasses. SOSTAC® was created by PR Smith; James delivers the sessions.</li>
</ul>

<h2>What Frances &amp; Kevin offers</h2>
<ul>
<li><strong><a href="/marketing-course-for-professionals/">Marketing Leadership Programme</a></strong>: seven weeks, live online, maximum 10 learners, accredited by the CPD Certification Service.</li>
<li><strong><a href="/sostac-masterclasses/">SOSTAC® Masterclasses</a></strong>: live marketing planning sessions, SOSTAC® accredited.</li>
<li><strong><a href="/marketing-courses-uk/">Specialist courses</a></strong> in areas including GA4, Digital PR, LinkedIn and AI.</li>
<li><strong><a href="/in-house-marketing-training-team-development/">In-house team training</a></strong> built around an organisation&#x27;s own priorities.</li>
</ul>

<h2>How we teach</h2>
<p>Programmes are live rather than pre-recorded, cohorts are small, and sessions are built around the real situations participants bring. The aim is practical change in how people work, not a certificate for its own sake.</p>

<h2>Results</h2>
<p>Graduates include marketers who have gone on to Head of Marketing and Marketing Director roles. Read and watch their stories on our <a href="/case-studies/">success stories</a> page.</p>

<h2>Contact</h2>
<p>Frances &amp; Kevin is based in Cheadle Hulme, Stockport, and teaches marketers across the UK online. <a href="/get-in-touch/">Get in touch</a> or email james@francesandkevin.co.uk.</p>
''',
  [], [],
  cta('Thinking about the next step in your career?', 'Take the free five-minute Marketing Leadership Readiness Score, or look at the Leadership Programme starting 21 January 2027.', '/marketing-leadership-readiness-score/', 'Take the Readiness Score'),
  sidebar('Marketing Leadership Programme', 'CPD accredited. Seven weeks live online, maximum 10 learners. Starts 21 January 2027.', '/marketing-course-for-professionals/', 'View the Programme'),
  schema_type='AboutPage', extra_schema=[PERSON], author=False)
