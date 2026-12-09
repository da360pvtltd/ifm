from partials import *
from pages_b import PAGES

def audit():
    pal = [('--black','#000000','Page background','dark'),('--ink','#0C0C0C','Footer background','dark'),('--field','#1C1C1C','Form fields','dark'),('--pill','#222222','Tag pills','dark'),('--bar','#343434','Carousel track','dark'),
           ('--gold','#EDC366','Brand gold: display type, gold section, tile buttons','light'),('--gold-amp','#E3BE6C','Script ampersand','light'),('--gold-line','#FFD069','Active nav underline','light'),('--gold-dot','#CAA05C','Footer legal dot','light'),
           ('--cta','#FF4111','Enquire / Submit buttons only','dark'),('--cta-ink','#47120E','Text on the white hero button','dark'),('--ghost-line','#717171','Outline button border','dark'),('--muted','#9E9E9E','Tag text','dark'),('--ph','#888888','Input placeholders','dark'),('--nav-dim','#E3E3E3','Nav links at 70% opacity','light'),('--text','#FFFFFF','Primary text','light')]
    sw = ''.join(f'<div style="border:1px solid #2b2b2b"><div style="height:96px;background:{h}"></div><div style="padding:14px"><strong>{h}</strong><br><code style="font-size:12px;color:var(--gold)">{v}</code><p class="muted" style="font-size:12.5px;margin-top:4px">{u}</p></div></div>' for v,h,u,_ in pal)
    sitemap = [('/','index.html','Home','Rebuilt from Figma; real stats, courses, stars, mentors'),
      ('/film-institute-in-bangalore-ifm-film-institute/','courses.html','Course Details','Was a list of 6 links — now filters, course finder quiz, comparison table, FAQ'),
      ('/acting-courses/','acting-course.html','Acting','Curriculum, journey, video, sticky brochure form, FAQ schema'),
      ('/modelling/','modelling-course.html','Modelling','Female / Male / Kids tabs, Grand Finale section, FAQ'),
      ('/film-making-direction-courses/','film-making-direction-course.html','Film Making & Direction','Tracks, script-to-screen pipeline, beyond-class, FAQ'),
      ('/acting-and-film-making-activities/','film-making-workshop.html','Film Making Workshop','Live page is empty — template with "register interest"'),
      ('/about-us-ifm-film-institute/','about.html','About','Story, stats, vision/mission, mentors, map'),
      ('/classroom-activities/','life-at-ifm.html','Classroom Activities','Live page is empty — filterable activity grid + productions'),
      ('/ifm-runway-shows/','runway-shows.html','Runway Shows','Panache feature, show-night inclusions, 4 YouTube embeds'),
      ('/meet-ifms-stars/','our-stars.html','Meet IFM\'s Stars','Uncaptioned 80-image grid → named alumni + "get featured" form'),
      ('/gallery/','gallery.html','Gallery','Filter chips + keyboard lightbox'),
      ('/our-clients/','clients.html','Our Clients','Live counters show "0+" — fixed; logo wall + casting brief form'),
      ('/blog-career-building-modelling-acting-ifm/','blog.html','Blog','Category filter; links to existing posts'),
      ('/film-institute-in-bangalore-contact-us/','contact.html','Contact','2-step call-back form, WhatsApp, map, fixed mailto'),
      ('/privacy-policy/','privacy-policy.html','Privacy Policy','Draft for legal review'),
      ('—','terms.html','Terms','New — draft'),('—','404.html','404','New')]
    sm = ''.join(f'<tr><td><code>{a}</code></td><td><a class="gold" href="{b}">{b}</a></td><th scope="row">{c}</th><td>{d}</td></tr>' for a,b,c,d in sitemap)
    issues = ['<strong>Our Clients</strong> shows "0 +" on all three counters — the count-up script never fires.',
      '<strong>Classroom Activities</strong> and <strong>Film Making Workshop</strong> pages have a heading and nothing else.',
      '<strong>Meet IFM\'s Stars</strong> is ~80 uncaptioned images — no names, roles or films.',
      'The contact page "Mail Us" link is malformed (<code>http://ifmfilminstitute@gmail.com</code>) and the contact form appears to have only a course dropdown.',
      'Instagram handles are inconsistent across pages (<code>ifm_modeling_agency</code>, <code>ifm_film_institute</code>, <code>ifm_acting_modeling_institute</code>) and two Facebook URLs are used.',
      'No fees, batch dates, syllabus, faculty bios or FAQs on any course page; every CTA just links to the contact page.',
      'About page gives "25+ years" and 5,000+ students but never states the founding year; 1995 appears only in a Facebook URL and the hero.',
      'Navigation labels differ from page titles (e.g. "Course Details" → a page titled "Top Film Institute In Bangalore").',
      'Blog has 31 pages of near-duplicate keyword posts ("#1 Top Modeling Agency…", "#1 Best Modeling Agency…").']
    comp = [('Tent Cinema (Bengaluru)','Course page runs Overview → Duration &amp; location → Why attend → 12-item contents list → What to expect → Instructors → Enquiry form → FAQs → Hours. Enquiry form: first name, email, phone, message with a 0/180 counter. Floating WhatsApp, courses dropdown in nav.','Adopted: contents list, "what to expect", FAQ on every course, floating WhatsApp, course dropdown.'),
      ('Annapurna College of Film &amp; Media','Hero slider → stats band → programmes → "Why choose us" cards → keyword marquee → student testimonial video → success stories → closing CTA with "Download brochure". Header "Apply Now".','Adopted: stats band, video testimonials, brochure-style lead form on course pages. Avoided: their stats also render "0+" — ours have static fallbacks.'),
      ('Whistling Woods International','Hero carousel with "Enquire now" on every slide, pipe-separated stats strip, leadership cards with video, ~30 technology-partner logos, prospectus download.','Adopted: logo wall as a trust signal, enquiry CTA on every hero, mentor cards.'),
      ('Guildhall School short courses','A "Key information" block at the top of every course: dates, times, age, fee, deadline, plus "spaces are limited".','Adopted: the key-facts bar under every course hero (duration, batches, mode, showcase, outcome).')]
    cp = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in comp)
    todos = ['<strong>Fees &amp; batch dates</strong> — not published anywhere on the live site. Pages say they are shared on the counselling call; add them if you want them public.',
      '<strong>Star bios</strong> — the Figma file used Lorem Ipsum. Replaced with neutral "IFM alumna · Model &amp; actor" lines; add real credits (films, brands, titles).',
      '<strong>Mentor photos</strong> — JN Ravi and Siri Ramesh in the Figma file look like stock photos (Siri Ramesh shows a man at a laptop). Replace with real portraits and add short bios.',
      '<strong>Testimonial &amp; classroom videos</strong> — carousels open a "coming soon" message until each card\'s <code>data-video</code> gets a YouTube ID. The four runway/production embeds use the real IDs from the live site.',
      '<strong>Hero video</strong> — hero uses the Figma still; swap in a <code>&lt;video&gt;</code> when footage is ready.',
      '<strong>Form delivery</strong> — with no backend set, forms validate and then open WhatsApp pre-filled with the enquiry. Set <code>formEndpoint</code> in <code>window.IFM_CONFIG</code> (Formspree, Google Apps Script, CRM webhook) to POST JSON instead.',
      '<strong>Workshop details</strong> — the live page has none; dates, duration and fee need adding.',
      '<strong>Fonts</strong> — Brigends Expanded and Brittany Signature are personal-use demo downloads; buy web licences before launch. The demo Brigends draws a "DEMO VERSION" badge instead of digits, &amp;, ? and @, so the CSS routes those characters to Montserrat Bold until the licensed file is dropped in.',
      '<strong>Image sources</strong> — several Figma images are screenshots, not originals: three course photos carried Magnific AI-editor toolbars and watermarks (replaced here with real IFM class photos), and some gallery shots include carousel arrows. Swap in the original photo files before launch.',
      '<strong>Legal</strong> — Privacy and Terms are drafts; refund policy is a placeholder.']
    body = f'''<main id="main">
{phero('Site audit &amp;<br>design system','What we scraped from ifmfilminstitute.in, how it maps to the new site, the palette and UI kit, competitor patterns, and what still needs real content.',['Site audit'],'stage-bg.webp','Revamp handbook')}
<section class="sec"><div class="wrap">
 <h2 class="h2">1 · Colour palette</h2><p class="muted mt-s maxw">Pulled from the approved Figma homepage build. The live WordPress/Elementor site exposes no global colours; its look is black with gold logo art. Rule: gold for brand moments, orange-red <strong>only</strong> for enquiry actions.</p>
 <div class="grid g4 mt-m">{sw}</div>
 <h2 class="h2 mt-l">2 · Typography (from the Figma file, 1920 px frame)</h2>
 <div class="tbl-wrap mt-m"><table class="tbl"><thead><tr><th>Role</th><th>Font</th><th>Size / line-height</th><th>Weight · case</th></tr></thead><tbody>
 <tr><th scope="row">Display (hero, OUR STARS)</th><td>Brigends Expanded</td><td>91.19 / normal · spotlight 60 / 54</td><td>400 · UPPER</td></tr>
 <tr><th scope="row">Script accent</th><td>Amalfi Coast ("Build Your Career in", "You")</td><td>45.6 · 75.6</td><td>400</td></tr>
 <tr><th scope="row">Ampersand</th><td>Brittany Signature, #E3BE6C</td><td>106.4</td><td>400</td></tr>
 <tr><th scope="row">Big heading (gold section)</th><td>Montserrat</td><td>61.19 / 64</td><td>600 · UPPER</td></tr>
 <tr><th scope="row">Section heading (dark)</th><td>Montserrat</td><td>28 / 31</td><td>500 · UPPER</td></tr>
 <tr><th scope="row">Tile title</th><td>Montserrat</td><td>36 / normal</td><td>700 · UPPER</td></tr>
 <tr><th scope="row">Intro paragraph</th><td>Montserrat</td><td>28 / 32</td><td>300</td></tr>
 <tr><th scope="row">Body</th><td>Montserrat</td><td>16–18 / 20–23</td><td>300–500</td></tr>
 <tr><th scope="row">Stats</th><td>Montserrat</td><td>60 · label 18</td><td>300 · label UPPER</td></tr>
 <tr><th scope="row">Nav, buttons</th><td>Bricolage Grotesque</td><td>18 / 23 · tile button 14</td><td>400 nav · 500 outline · 600 solid · 700 tile</td></tr>
 <tr><th scope="row">Footer copy</th><td>Inter · legal links Golos Text</td><td>16 / 27.2 · 14 · 16</td><td>300 / 400</td></tr>
 </tbody></table></div>
 <p class="muted mt-s maxw">All sizes are Figma pixels at a 1920 px frame. In code they are written as <code>[[n]]</code> in <code>build/fx.src.css</code> and compile to <code>calc(n * var(--u))</code>, where <code>--u</code> = viewport width / 1920 on screens 1024 px and wider. That keeps every page proportionally identical to the Figma at any desktop width.</p>
 <h2 class="h2 mt-l">3 · UI kit</h2>
 <div class="flex mt-m"><a class="fbtn fbtn--cta" href="#">Enquire now</a><a class="fbtn fbtn--white" href="#">Enquire now</a><a class="fbtn fbtn--black" href="#">Enquire now</a><a class="fbtn fbtn--line" href="#">Explore Life @IFM</a><span class="h-tile__btn" style="position:static;display:inline-flex">KNOW MORE</span><span class="ftag">Gallery</span></div>
 <p class="muted mt-m maxw">Components used across pages: header with dropdowns + mobile drawer, page hero with breadcrumbs, key-facts bar, course tiles, course cards, carousels (arrows, swipe, keyboard), video cards, lite YouTube embeds, bento and masonry galleries with lightbox, accordion FAQs (with FAQ schema), tabs, journey timeline, production pipeline, grand-finale grid, comparison table, course-finder quiz, logo marquee and wall, stats counters, enquiry / multi-step / casting / alumni forms, sticky mobile action bar and floating WhatsApp.</p>
</div></section>
<section class="sec sec--ink"><div class="wrap">
 <h2 class="h2">4 · Sitemap: old → new</h2>
 <div class="tbl-wrap mt-m"><table class="tbl"><thead><tr><th>Live URL</th><th>New file</th><th>Page</th><th>What changed</th></tr></thead><tbody>{sm}</tbody></table></div>
 <p class="note mt-m">Set 301 redirects from each live URL to its new page so search rankings carry over. Canonical tags in each new page already point at the live URLs.</p>
</div></section>
<section class="sec"><div class="wrap split split--top">
 <div><h2 class="h2">5 · Content<br>inventory</h2></div>
 <div class="acc">
  <details open><summary>Business details</summary><div class="acc__body"><ul><li>IFM Film Institute / IFM Indian Film Makers, Bengaluru — since 1995, "25+ years", tagline "Where passion meets purpose"</li><li>{ADDR}</li><li>{PHONE} (call + WhatsApp) · {EMAIL}</li><li>Map: 12.9754, 77.6030 · {MAPS}</li><li>Instagram: ifm_modeling_agency, ifm_film_institute · Facebook: star.creator.film.makers · YouTube: @ifmindianfilmmakers6830</li><li>Hero badge: 405 ratings</li></ul></div></details>
  <details><summary>Numbers</summary><div class="acc__body"><ul><li>5,000+ students (About)</li><li>3,000+ models, 500+ brand collaborations, 300+ lead actors (Figma; live counters broken)</li></ul></div></details>
  <details><summary>Courses</summary><div class="acc__body"><ul><li>Film Acting, Screen Acting · Film Making (Foundation, Advanced, Specialised: screenwriting, documentary, acting for film) · Film Direction · Female, Male, Kids (4+) &amp; Teen Modelling · Film Making Workshop</li><li>All: regular 4 months, weekend 6 months, in person</li><li>Acting skills: dialogue &amp; voice modulation, expression &amp; body language, character analysis &amp; improvisation, audition prep, camera awareness, confidence &amp; personality</li><li>Modelling: ramp turns, stage presence, fashion/commercial/pageant, posing, grooming, portfolio, casting</li><li>Modelling inclusions: portfolio shoot, 5-star grand finale, make-up &amp; hair, designer costumes, media coverage, stills &amp; video, dinner party, crown/tiara, sash, brooch, trophy</li></ul></div></details>
  <details><summary>People</summary><div class="acc__body"><ul><li>Mentors: JN Ravi (Founder), Madhusudhan KJ (film education), R Ananth Raju (Film Direction), Siri Ramesh (Modelling)</li><li>Stars: Chinmayee, Ajay, Divya Suresh, Ramiz</li><li>Image filenames on the Stars page mention Mungaru Male 2, Viraat, Ondu Romantic Crime Kathe, Hogenakkal — roles unconfirmed, so not used as claims</li></ul></div></details>
  <details><summary>Media, events, video</summary><div class="acc__body"><ul><li>Panache Fashion Week / Panache Summer Runway 2022 (IFM Runway Series)</li><li>Logos: India Couture Week, Lakmé Fashion Week, FDCI, Blenders Pride Fashion Tour, Hombale Films, Big Bang 2019, Orion Model Hunt 2026, BLR Model Hunt 2026, TNIT, ACFA Awards, Times of India</li><li>YouTube IDs: 4sEHGAPXHzI, tweUdn1CY34, 3UYTVfc6vTk, LLrY2bJmq_c</li></ul></div></details>
  <details><summary>Blog</summary><div class="acc__body">31 pages of posts; latest 10 are listed on blog.html with original URLs.</div></details>
 </div>
</div></section>
<section class="sec sec--ink"><div class="wrap">
 <h2 class="h2">6 · Problems on the live site</h2>
 <ul class="ticks mt-m maxw">{''.join(f'<li>{x}</li>' for x in issues)}</ul>
</div></section>
<section class="sec"><div class="wrap">
 <h2 class="h2">7 · Competitor patterns</h2>
 <div class="tbl-wrap mt-m"><table class="tbl"><thead><tr><th>School</th><th>Course pages, forms &amp; sections</th><th>What we took</th></tr></thead><tbody>{cp}</tbody></table></div>
 <h3 class="h3 mt-l">Unique sections per page in the new build</h3>
 <ul class="ticks ticks--2 mt-s"><li>Courses — course-finder quiz + comparison table</li><li>Acting — 6-module curriculum, 5-step journey</li><li>Modelling — Female/Male/Kids tabs + Grand Finale grid</li><li>Film making — tracks + script-to-screen pipeline</li><li>Workshop — 4-step day plan + register interest</li><li>Life @IFM — filterable classroom grid</li><li>Runway — show-night inclusions + embeds</li><li>Stars — alumni "get featured" form</li><li>Brands — casting-brief form for B2B leads</li><li>Contact — 2-step call-back form with kids fields</li></ul>
</div></section>
<section class="sec sec--gold"><div class="wrap">
 <h2 class="h2">8 · Still needs real content</h2>
 <ul class="ticks mt-m maxw">{''.join(f'<li>{x}</li>' for x in todos)}</ul>
</div></section>
</main>'''
    return head('Site audit & design system | IFM revamp','Internal: scrape, palette, UI kit, sitemap and open items for the IFM website revamp.','site-audit.html','').replace('<meta name="description"','<meta name="robots" content="noindex"><meta name="description"') + header('', solid=True) + body + footer()
PAGES['site-audit.html'] = audit
