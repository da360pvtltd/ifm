# Shared partials for the IFM static site build
from seo import seo_faqs, meta_tags, json_ld
import videos

PHONE = "+91 96114 34987"
TEL = "+919611434987"
WA = "919611434987"
EMAIL = "ifmfilminstitute@gmail.com"
STREET = "35, Church Gate, next to Hotel High Gates, Church Street, Mahatma Gandhi Rd"
ADDR = STREET + ", Bengaluru, Karnataka 560001"
HOURS = "Open daily, 9:30 am – 8 pm"
MAPS = "https://maps.app.goo.gl/EgMPBeAuwLhHKcUr9"
IG_MAIN = "https://www.instagram.com/ifm_modeling_agency/"
IG_FILM = "https://www.instagram.com/ifm_film_institute/"
FB = "https://www.facebook.com/star.creators.since1995"
YT = "https://www.youtube.com/@ifmindianfilmmakers6830"
PIN = "https://www.pinterest.com/ifmfilminstitute/"

ORG = {
 'name': 'IFM Film Institute', 'alternateName': 'IFM Indian Film Makers', 'foundingDate': '1995',
 'description': 'IFM Film Institute in Bangalore offers practical training for aspiring actors, filmmakers and models through acting classes, filmmaking courses and modeling courses.',
 'logo': 'https://ifmfilminstitute.in/assets/fig/logo-header.png', 'image': 'https://ifmfilminstitute.in/assets/fig/hero.webp',
 'telephone': TEL, 'email': EMAIL,
 'address': {'@type': 'PostalAddress', 'streetAddress': STREET, 'addressLocality': 'Bengaluru', 'addressRegion': 'Karnataka', 'postalCode': '560001', 'addressCountry': 'IN'},
 'geo': {'@type': 'GeoCoordinates', 'latitude': 12.9754073, 'longitude': 77.6029954}, 'hasMap': MAPS,
 'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'], 'opens': '09:30', 'closes': '20:00'}],
 'sameAs': [IG_MAIN, IG_FILM, FB, YT, PIN],
}

I = {
 'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 21s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
 'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'wa':'<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.2 5 5 0 0 0 1 2.7 11.5 11.5 0 0 0 4.4 3.9c1.6.7 2.3.8 3.1.6a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>',
 'ig':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/></svg>',
 'fb':'<svg viewBox="0 0 24 24"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8z"/></svg>',
 'yt':'<svg viewBox="0 0 24 24"><path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .4-3.8 31 31 0 0 0-.4-3.8zM10 15V9l5.2 3z"/></svg>',
 'arrow':'<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2 10 10 2M4 2h6v6"/></svg>',
 'left':'<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m10 3-5 5 5 5"/></svg>',
 'right':'<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8"><path d="m6 3 5 5-5 5"/></svg>',
 'play':'<svg viewBox="0 0 24 24"><path d="M6 4l15 8-15 8z"/></svg>',
 'users':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15 14.5c3 0 6 1.6 6 5"/></svg>',
 'film':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="4" width="18" height="16" rx="1"/><path d="M7 4v16M17 4v16M3 8h4M3 12h4M3 16h4M17 8h4M17 12h4M17 16h4"/></svg>',
 'mic':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
 'camera':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 8h4l2-3h6l2 3h4v11H3z"/><circle cx="12" cy="13" r="3.5"/></svg>',
 'star':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/></svg>',
 'award':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/></svg>',
 'clap':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 10h18v10H3zM3 10l2-5 16-1 .5 3M8 5l2 5M13 4.6l2 5.4"/></svg>',
 'mask':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 5c5 2 11 2 16 0v6a8 8 0 0 1-16 0z"/><path d="M8 10h2M14 10h2M9 15c2 1.3 4 1.3 6 0"/></svg>',
 'hanger':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 7a2 2 0 1 1 2-2c0 1-2 1.5-2 3l9 7.5a1 1 0 0 1-.7 1.5H3.7a1 1 0 0 1-.7-1.5z"/></svg>',
 'chev':'<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m2.5 4.5 3.5 3.5 3.5-3.5"/></svg>',
}

# Google Apps Script web app URL (ends in /exec). Code: google-apps-script/Code.gs
FORM_URL = 'https://script.google.com/macros/s/AKfycbzFu72IhWS17NTGKJwPEIlksbsiNq7TaUyDnzgo4zyrHGc-xyF4YX0N8c5JHRe3xew/exec'

COURSES = [
 ('film-acting','Film Acting Course'),
 ('screen-acting','Screen Acting Course'),
 ('film-making','Film Making Course'),
 ('film-direction','Film Direction Course'),
 ('female-modelling','Female Modeling'),
 ('male-modelling','Male Modeling'),
 ('kids-teen-modelling','Kids & Teen Modeling'),
 ('workshop','Film Making Workshop'),
 ('not-sure','Not sure yet — help me choose'),
]

NAV = [
 ('index.html','Home',None),
 ('courses.html','Courses',[
   ('acting-classes-bangalore.html','Acting','Film & screen acting'),
   ('modeling-courses-bangalore.html','Modeling','Female, male, kids & teen'),
   ('film-academy-bangalore.html','Film Making','Foundation to advanced'),
   ('film-direction-course-bangalore.html','Film Direction','Direct your own short film'),
   ('film-making-workshop.html','Film Making Workshop','Short-format intensive'),
   ('courses.html','All courses','Compare & find your fit'),
   ('modeling-agency-bangalore.html','Modeling Agency','Book talent or join as a model'),
 ]),
 ('life-at-ifm.html','Life @IFM',[
   ('life-at-ifm.html','Classroom & Productions','Inside the studio'),
   ('runway-shows.html','Runway Shows','Panache Fashion Week'),
   ('gallery.html','Gallery','Moments that tell our story'),
 ]),
 ('our-stars.html','Our Alumni &amp; Stars',None),
 ('acting-academy-bangalore.html','About',[
   ('acting-academy-bangalore.html','About IFM','30+ years · Since 1995'),
   ('clients.html','Brands & Media','Who we work with'),
   ('blog.html','Blog','Career guides'),
 ]),
 ('contact.html','Contact',None),
]

def course_options(selected=None, include_blank=True):
    out = ['<option value="">Select a course</option>'] if include_blank else []
    for v,l in COURSES:
        s = ' selected' if v==selected else ''
        out.append(f'<option value="{v}"{s}>{l}</option>')
    return ''.join(out)

def head(page, title=None, desc=None, faqs=None):
    """title/desc are only needed for pages that are not in seo_data.json."""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="claude:search" content="A multi-page website for a film, acting and modelling school, styled black and gold with large display type. Visitors browse courses, a course-finder quiz, runway shows, alumni, a filterable gallery and enquiry forms. A film institute or acting academy site redesign.">
{meta_tags(page, title, desc)}
<meta name="theme-color" content="#000000">
<link rel="icon" href="assets/fig/logo-header.png">
<script>document.documentElement.style.setProperty("--vw",document.documentElement.clientWidth+"px")</script>
<link rel="preload" href="assets/fonts/brigends.otf" as="font" type="font/otf" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v=10">
<link rel="stylesheet" href="assets/css/fx.css?v=17">
{json_ld(page, ORG, title, desc, faqs)}
<script>window.IFM_CONFIG={{whatsapp:"{WA}",formEndpoint:"{FORM_URL}"}};</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

FNAV = [
 ('index.html','Home',None,'is-home'),
 ('courses.html','Courses',[
   ('acting-classes-bangalore.html','Acting','Film & screen acting'),
   ('modeling-courses-bangalore.html','Modeling','Female, male, kids & teen'),
   ('film-academy-bangalore.html','Film Making','Foundation to advanced'),
   ('film-direction-course-bangalore.html','Film Direction','Direct your own short film'),
   ('film-making-workshop.html','Film Making Workshop','Short-format intensive'),
   ('courses.html','All courses','Compare & find your fit'),
   ('modeling-agency-bangalore.html','Modeling Agency','Book talent or join as a model'),
 ],''),
 ('life-at-ifm.html','Life @IFM',[
   ('life-at-ifm.html','Classroom & Productions','Inside the studio'),
   ('runway-shows.html','Runway Shows','Panache Fashion Week'),
   ('gallery.html','Gallery','Moments that tell our story'),
 ],''),
 ('our-stars.html','Student Work',[
   ('our-stars.html','Our Alumni &amp; Stars','Alumni in films &amp; campaigns'),
   ('life-at-ifm.html#productions','Productions','Short films & web series'),
 ],''),
 ('index.html#testimonials','Testimonial',None,''),
]
CURRENT = {'courses.html':'courses.html','acting-classes-bangalore.html':'courses.html','modeling-courses-bangalore.html':'courses.html','film-academy-bangalore.html':'courses.html','film-direction-course-bangalore.html':'courses.html','film-making-workshop.html':'courses.html','modeling-agency-bangalore.html':'courses.html',
           'life-at-ifm.html':'life-at-ifm.html','runway-shows.html':'life-at-ifm.html','gallery.html':'life-at-ifm.html','our-stars.html':'our-stars.html','index.html':'index.html'}

def header(page, solid=False):
    cur = CURRENT.get(page,'')
    items=[]
    for idx,(href,label,sub,cls) in enumerate(FNAV):
        ac = ' aria-current="page"' if href==cur else ''
        c = f' class="{cls}"' if cls else ''
        if sub:
            dd_id = f'nav-dd-{idx}'
            dd = f'<button type="button" class="fnav__toggle" aria-expanded="false" aria-controls="{dd_id}" aria-label="{label} submenu">{I["chev"]}</button><div class="dd" id="{dd_id}"><div class="dd__in">' + ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==page else ""}>{l}<small>{d}</small></a>' for h,l,d in sub) + '</div></div>'
            items.append(f'<li class="has-dd"><a href="{href}"{c}{ac}>{label}</a>{dd}</li>')
        else:
            items.append(f'<li><a href="{href}"{c}{ac}>{label}</a></li>')
    groups = [('Courses',[(h,l) for h,l,d in FNAV[1][2]]),
              ('Life @IFM',[('life-at-ifm.html','Classroom & Productions'),('runway-shows.html','Runway Shows'),('gallery.html','Gallery'),('our-stars.html','Our Alumni &amp; Stars')]),
              ('About IFM',[('acting-academy-bangalore.html','About'),('clients.html','Brands & Media'),('blog.html','Blog'),('contact.html','Contact')])]
    home_cur = ' aria-current="page"' if page=='index.html' else ''
    drawer = f'<a href="index.html"{home_cur}>Home</a>' + ''.join(f'<p class="group">{g}</p><div class="sub">' + ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==page else ""}>{l}</a>' for h,l in links) + '</div>' for g,links in groups)
    cls = 'hdr hdr--solid' if solid else 'hdr'
    return f'''<header class="{cls}">
 <div class="hdr__in">
  <a class="hdr__logo" href="index.html" aria-label="IFM Film Institute home"><img src="assets/fig/logo-header.png" alt="IFM Indian Film Makers" width="202" height="181"></a>
  <nav aria-label="Main"><ul class="fnav">{''.join(items)}</ul></nav>
  <a class="fbtn fbtn--cta hdr__enq" href="contact.html#enquire">Enquire now</a>
  <button type="button" class="hburger burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><span class="hburger__bars" aria-hidden="true"><i></i><i></i><i></i></span></button>
 </div>
</header>
<div class="drawer-backdrop" aria-hidden="true"></div>
<nav class="drawer" id="drawer" aria-label="Full menu" aria-hidden="true">
 <div class="drawer__head"><span class="drawer__label">Menu</span><button type="button" class="drawer__close" aria-label="Close menu">&times;</button></div>
 {drawer}<a class="fbtn fbtn--cta" href="contact.html#enquire">Enquire now</a>
</nav>
'''

def footer():
    ql = [('index.html','Home'),('acting-academy-bangalore.html','About'),('courses.html','Courses'),('life-at-ifm.html','Life@IFM'),('life-at-ifm.html#productions','Student Work'),('gallery.html','Gallery'),('index.html#testimonials','Testimonial'),('contact.html','Contact')]
    svc = [('modeling-courses-bangalore.html#female','Female Modeling'),('modeling-courses-bangalore.html#male','Male Modeling'),('modeling-courses-bangalore.html#kids','Kids & Teenage Modeling'),('acting-classes-bangalore.html','Film Acting Course'),('film-direction-course-bangalore.html','Film Direction Course'),('film-academy-bangalore.html','Film Making Course'),('modeling-agency-bangalore.html','Modeling Agency')]
    li = lambda xs: ''.join(f'<li><a href="{h}">{l.replace("&","&amp;")}</a></li>' for h,l in xs)
    return f'''<footer class="ftr">
 <a class="ftr__logo" href="index.html" aria-label="IFM home"><img src="assets/fig/logo-footer.png" alt="IFM Indian Film Makers" width="391" height="350"></a>
 <p class="ftr__about">Building actors, models and filmmakers in Bengaluru for 30+ years - since 1995.</p>
 <span class="ftr__rule" aria-hidden="true"></span>
 <p class="ftr__follow">Follow On Socials</p>
 <ul class="ftr__social">
  <li><a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube">&#xf167;</a></li>
  <li><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">&#xf39e;</a></li>
  <li><a href="{IG_MAIN}" target="_blank" rel="noopener" aria-label="Instagram">&#xf16d;</a></li>
 </ul>
 <div class="ftr__cols">
  <div class="ftr__col ftr__col--quick"><h4>Quick Links</h4><ul>{li(ql)}</ul></div>
  <div class="ftr__col ftr__col--svc"><h4>Our Services</h4><ul>{li(svc)}</ul></div>
  <div class="ftr__col ftr__col--news"><h4>Our Newsletter</h4>
   <form class="fnews" data-newsletter novalidate><label class="sr-only" for="nl-email">Email address</label><input id="nl-email" type="email" placeholder="Enter Email Address *" autocomplete="email" aria-describedby="nl-err" required><button type="submit" aria-label="Subscribe"><img src="assets/fig/5b282.svg" alt=""></button></form>
   <p class="fnews-err err" id="nl-err" aria-live="polite"></p>
   <p class="fnews-note">*Subscribe to get the latest updates,<br>tips, and special offers.</p>
  </div>
 </div>
 <div class="ftr__bottom"><p class="ftr__copy">Copyright © <span data-year>2026</span> IFM. All rights reserved.</p><p class="ftr__legal"><a href="privacy-policy.html">Privacy Policy</a><i aria-hidden="true"></i><a href="terms.html">Terms &amp; Conditions</a></p></div>
</footer>
<nav class="social-float" aria-label="Quick contact">
 <a href="tel:{TEL}" aria-label="Call IFM">{I['phone']}</a>
 <a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Chat with IFM on WhatsApp">{I['wa'].replace('<svg','<svg fill="currentColor"')}</a>
</nav>
<nav class="mbar" aria-label="Quick actions">
 <a href="tel:{TEL}" aria-label="Call IFM">{I['phone']}</a>
 <a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="Chat with IFM on WhatsApp">{I['wa'].replace('<svg','<svg fill="currentColor"')}</a>
 <a class="go" href="contact.html#enquire">Enquire</a>
</nav>
<button class="back-to-top" type="button" aria-label="Back to top" title="Back to top" hidden>
 <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 14 6-6 6 6"/><path d="M12 8v12"/></svg>
</button>
<script src="assets/js/site.js?v=12" defer></script>
</body>
</html>'''

def phero(title_html, lead, crumbs, img='hero-stage.webp', eyebrow='', actions='', extra='', pos='50% 22%'):
    cr = '<li><a href="index.html">Home</a></li>' + ''.join(f'<li>{c}</li>' if not isinstance(c,tuple) else f'<li><a href="{c[0]}">{c[1]}</a></li>' for c in crumbs)
    src = img if img.startswith('assets/') else f'assets/img/{img}'
    return f'''<section class="phero">
 <div class="phero__bg"><img src="{src}" alt="" fetchpriority="high" style="object-position:{pos}"></div>
 <div class="wrap">
  <ol class="crumbs" aria-label="Breadcrumb" style="list-style:none;padding:0">{cr}</ol>
  <h1 class="display h1">{title_html.replace('&amp;','<span class="amp">&amp;</span>')}</h1>
  <p class="lead">{lead}</p>
  {f'<div class="phero__actions">{actions}</div>' if actions else ''}
  {extra}
 </div>
</section>'''

def field(name, label, typ='text', req=True, ph='', full=False, extra='', auto=''):
    r = ' required' if req else ''
    star = ' <span class="req">*</span>' if req else ''
    fid = f'f-{name}-{{fid}}'
    ac = f' autocomplete="{auto}"' if auto else ''
    cls = ' full' if full else ''
    if typ == 'textarea':
        ctl = f'<textarea class="textarea" id="{fid}" name="{name}" placeholder="{ph}"{r}{extra}></textarea>'
    else:
        ctl = f'<input class="input" id="{fid}" name="{name}" type="{typ}" placeholder="{ph}"{ac}{r}{extra}>'
    return f'<div class="field{cls}"><label for="{fid}">{label}{star}</label>{ctl}<span class="err" aria-live="polite"></span></div>'

def enquiry_form(fid, preset=None, title='', compact=False, submit='Submit enquiry'):
    hide_course = ''
    parts = [
      field('name','Full name',ph='Your full name',auto='name'),
      field('phone','Phone number','tel',ph='10-digit mobile',auto='tel'),
      field('email','Email ID','email',ph='you@example.com',auto='email'),
      f'<div class="field"><label for="f-course-{{fid}}">Course <span class="req">*</span></label><select class="select" id="f-course-{{fid}}" name="course" required>{course_options(preset)}</select><span class="err" aria-live="polite"></span></div>',
    ]
    if not compact:
        parts.append('''<div class="field full"><span style="font-size:12px;letter-spacing:.06em;color:#bdbdbd">Preferred batch</span><div class="radios" role="radiogroup" aria-label="Preferred batch">
<label><input type="radio" name="batch" value="Regular (4 months)"><span>Regular · 4 months</span></label>
<label><input type="radio" name="batch" value="Weekend (6 months)"><span>Weekend · 6 months</span></label>
<label><input type="radio" name="batch" value="Not sure"><span>Not sure</span></label></div></div>''')
        parts.append('<div class="cond full" data-show-if="course=kids-teen-modelling" hidden><div class="form">' +
          field('parent','Parent / guardian name',ph='Name of parent or guardian',extra=' data-req').replace('class="field"','class="field"') +
          field('age','Child\'s age','number',ph='Age in years',extra=' min="4" max="19" data-req') + '</div></div>')
        parts.append(field('message','Anything we should know?','textarea',req=False,ph='Experience, goals, preferred call time…',full=True))
    parts.append('<div class="hp" aria-hidden="true" style="position:absolute;left:-9999px"><label>Leave empty<input name="website" tabindex="-1" autocomplete="off"></label></div>')
    parts.append('<div class="field full"><label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree to be contacted by IFM on call, WhatsApp or email about my enquiry.</span></label><span class="err" aria-live="polite"></span></div>')
    parts.append(f'<div class="full flex"><button class="btn btn--cta" type="submit">{submit}</button><span class="form-note">We usually respond within one working day.</span></div>')
    html = ''.join(parts).replace('{fid}', fid)
    t = f'<h3 class="h3">{title}</h3>' if title else ''
    return f'''{t}<form class="form mt-s" data-form="enquiry-{fid}" novalidate>{html}</form>
<div class="form-success" role="status"><h3 class="h3">Thank you — your enquiry is in.</h3><p>Our admissions team will call you shortly to talk through courses, batches and fees.</p><p class="form-note mt-s" data-wa-note hidden>We've also opened WhatsApp with your details filled in — just press send.</p></div>'''

def ig_badge(href):
    return f'<a class="ig" href="{href}" target="_blank" rel="noopener" aria-label="Instagram">{I["ig"]}</a>'

def carousel(items_html, extra_cls=''):
    return f'''<div class="carousel {extra_cls}">
 <div class="carousel__track">{items_html}</div>
 <div class="carousel__ctrl"><span class="carousel__bar"><i></i></span><button type="button" class="cbtn" data-prev aria-label="Previous">{I['left']}</button><span class="carousel__count">1 / 1</span><button type="button" class="cbtn" data-next aria-label="Next">{I['right']}</button><span class="carousel__bar" style="visibility:hidden"></span></div>
</div>'''

def short_attr(vid):
    return ' data-short' if videos.BY_ID.get(vid, {}).get('short') else ''

def yt(vid, title):
    return f'<div class="yt" data-id="{vid}" data-title="{title}"><button type="button" aria-label="Play video: {title}">{I["play"]}</button></div>'

def vidrow(heading, text, items, cls=''):
    """A section with a carousel of YouTube videos: items = [(id, caption)]"""
    cards = ''.join(vcard(None, cap, vid=v) for v,cap in items)
    return f'<section class="sec {cls}"><div class="wrap sec-head"><h2 class="h2">{heading}</h2><p>{text}</p></div>{carousel(cards)}</section>'

# Every story plays that person's own video
STORIES = [('testi-1.webp','Agutsya, IFM Mr. India 2024','JBHgn99PBMM'),('testi-2.webp','Pravalika','2Bvk_I9bXbU'),('testi-3.webp','Chinmayee Yoga Deepthi','wPpkwgxsUS8'),('testi-4.webp','Chinmayee','hSLjNP6V3Qs'),('testi-5.webp','Nischal Talpady','TIeoCBxeq9A'),
    (None,'Amrita Raj','YV6ScKuEj3M'),(None,'Lakshita Tilagaraj, Miss Grand India 2026','QRrZs0cZSSw'),(None,'Shipra Singh, IFM Miss India Supermodel 2026','ht2DZN_JxmU'),(None,'Revanth','tE40fEwqypU'),(None,'Aranya','9ojKjLie3pw'),(None,'Sania','qi_zmCRVVg4'),(None,'Adarsh','VhKyaunBK5M'),(None,'Ashley','FxwIR5sdEfw'),(None,'Tarun Royal','ek8UpZR5e0Q'),(None,'Krishna Kumari','mfndkG6_cDc'),(None,'Dr. Aiswarya','uXpAH5ffCYc'),(None,'Chetana','CyjtbTvaYC0'),(None,'Avni','F5jHRwqNnWQ'),(None,'Madhura Suresh, Miss South India','OPyTY2GJD3A')]

def vcard(img, cap='', vid='TODO', wide=False, alt='', pos=''):
    """img=None uses the video's own YouTube thumbnail."""
    w = ' vcard--wide' if wide else ''
    if img is None:
        img = videos.thumb(vid)
        if not videos.BY_ID[vid]['portrait']: w += ' vcard--16x9'
    c = f'<span class="vcard__cap">{cap}</span>' if cap else ''
    st = f' style="object-position:{pos}"' if pos else ''
    src = img if img.startswith(('assets/','https://')) else f'assets/img/{img}'
    return f'<figure class="vcard{w}" style="margin:0"><img src="{src}" alt="{alt or cap}" loading="lazy"{st}><button type="button" class="vcard__play" data-video="{vid}"{short_attr(vid)} aria-label="Play video{": "+cap if cap else ""}"><span>{I["play"]}</span></button>{c}</figure>'

def faq(items, numbered=False):
    out = []
    for i,(q,a) in enumerate(items,1):
        n = f'<span><span class="n">{i:02d}</span>{q}</span>' if numbered else q
        out.append(f'<details><summary>{n}</summary><div class="acc__body">{a}</div></details>')
    return '<div class="acc">' + ''.join(out) + '</div>'

LOGOS = [('l-icw','India Couture Week'),('l-bigbang','Big Bang 2019'),('l-fdci','Fashion Design Council of India'),('l-hombale','Hombale Films'),('l-blenders','Blenders Pride Fashion Tour'),('l-orion','Orion Model Hunt 2026'),('l-lakme','Lakmé Fashion Week'),('l-blrmodelhunt','BLR Model Hunt 2026')]
def marquee():
    imgs = ''.join(f'<img src="assets/logos/{f}.webp" alt="{a}" loading="lazy">' for f,a in LOGOS)
    dup = ''.join(f'<img src="assets/logos/{f}.webp" alt="" aria-hidden="true" loading="lazy">' for f,a in LOGOS)
    return f'<div class="marquee" role="region" aria-label="Brands and platforms our talent has worked with"><div class="marquee__track">{imgs}{dup}</div></div>'

def spotlight(fid='spot'):
    return fspot(fid)

def _old_spotlight(fid='spot'):
    return f'''<section class="sec" id="enquire">
 <div class="wrap">
  <div class="spot">
   <h2 class="display">The spotlight<br>is waiting for</h2>
   <span class="script" aria-hidden="true">You</span>
   <p>Take the first step towards your creative ambitions. Connect with our team to explore courses, batch schedules and training opportunities.</p>
   {enquiry_form(fid, compact=True, submit='Submit')}
  </div>
 </div>
</section>'''

MENTORS = [
 ('assets/fig/mentor-jn-ravi.webp','JN Ravi','Founder','50% 15%'),
 ('assets/fig/mentor-madhusudhan.webp','Madhusudhan KJ','Film education specialist','50% 15%'),
 ('assets/fig/mentor-ananth-raju.webp','R Ananth Raju','Film Direction','50% 10%'),
 ('assets/alumina/Bengaluru-Srinidhi.jpg','Srinidhi Bengaluru','Mentor','50% 15%'),
]
def mentors_grid():
    return '<div class="grid g4">' + ''.join(f'<article class="mentor rv"><div class="mentor__img"><img src="{img}" alt="{n}, {r}" loading="lazy" style="object-position:{pos}"></div><h3>{n}</h3><p>{r}</p></article>' for img,n,r,pos in MENTORS) + '</div>'

STARS = [
 ('assets/fig/star-chinmayee.webp','Chinmayee','IFM alumna · Model & actor','50% 14%'),
 ('assets/alumina/ashika_.s._shetty.png','Ashika Shetty','IFM alumna · Actor','50% 50%'),
 ('assets/alumina/divyasuresh.official.png','Divya Suresh Rao','IFM alumna · Actor','58% 12%'),
 ('assets/alumina/lakshit.png','Lakshit','IFM alumnus','50% 50%'),
]
def stars_block(gold=True):
    return '<div class="stars">' + ''.join(f'<article class="star rv"><div class="star__img"><img src="{img}" alt="{n}" loading="lazy" style="object-position:{pos}"></div><div class="star__row"><h3>{n}</h3>{ig_badge(IG_MAIN)}</div><p>{d}</p></article>' for img,n,d,pos in STARS) + '</div>'

def fspot(fid='spot'):
    return f'''<section class="h-spot" id="enquire" aria-labelledby="spot-{fid}">
 <h2 class="h-spot__h" id="spot-{fid}">The spotlight<br>is waiting for</h2>
 <span class="h-spot__you" aria-hidden="true">You</span>
 <p class="h-spot__p">Take the first step towards your creative ambitions. Connect with our team to explore courses, batch schedules and training opportunities.</p>
 <form class="h-form" data-form="enquiry-{fid}" novalidate>
  <div class="h-form__grid">
   <div class="fi field"><label class="sr-only" for="{fid}-name">Full name</label><input id="{fid}-name" name="name" type="text" placeholder="Full Name*" autocomplete="name" required><span class="err" aria-live="polite"></span></div>
   <div class="fi field"><label class="sr-only" for="{fid}-phone">Phone number</label><input id="{fid}-phone" name="phone" type="tel" placeholder="Phone Number*" autocomplete="tel" required><span class="err" aria-live="polite"></span></div>
   <div class="fi field"><label class="sr-only" for="{fid}-email">Email ID</label><input id="{fid}-email" name="email" type="email" placeholder="Email ID*" autocomplete="email" required><span class="err" aria-live="polite"></span></div>
   <div class="fi field"><label class="sr-only" for="{fid}-course">Course</label><div class="fi__sel"><select id="{fid}-course" name="course" required><option value="" selected disabled>Course*</option>{''.join(f'<option value="{v}">{l}</option>' for v,l in COURSES)}</select><img class="chev" src="assets/fig/b92bf.svg" alt="" aria-hidden="true"></div><span class="err" aria-live="polite"></span></div>
  </div>
  <div class="hp" aria-hidden="true"><input name="website" tabindex="-1" autocomplete="off"></div>
  <button class="fbtn fbtn--cta h-form__submit" type="submit">Submit</button>
 </form>
 <div class="form-success" role="status"><h3 class="h3">Thank you — your enquiry is in.</h3><p>Our admissions team will call you shortly to talk through courses, batches and fees.</p><p class="form-note mt-s" data-wa-note hidden>We've also opened WhatsApp with your details filled in — just press send.</p></div>
</section>'''
