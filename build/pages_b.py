import os
from urllib.parse import quote
from html import escape as html_escape

from partials import *
from pages_a import PAGES

# ---------------------------------------------------------------- ABOUT
def about():
    fq = seo_faqs('acting-academy-bangalore.html')
    pillars = [('mask','Act in real films','Students act in films IFM produces, gaining on-set experience long before their first audition.'),
               ('clap','Direct real films','Direction students get materials and resources — and IFM produces films for them to direct.'),
               ('users','Industry mentors','Faculty are experienced, working professionals passionate about teaching and mentoring.'),
               ('award','A path after training','Auditions and placements for films, TV serials, ad shoots and runway shows.')]
    pl = ''.join(f'<article class="rv"><span class="icon">{I[ic]}</span><h3 class="h3 mt-s">{t}</h3><p class="mt-s" style="font-size:14.5px">{d}</p></article>' for ic,t,d in pillars)
    body = f'''<main id="main">
{phero('Acting Academy<br>in Bangalore','Where passion meets purpose. Founded in 1995, IFM Film Institute brings 30+ years of experience in acting, modeling and film making education.',['About'],'assets/fig/g-award.webp','About IFM',pos='50% 18%')}
<section class="sec"><div class="wrap split">
 <div><h2 class="h2">30+ years of<br>making stars</h2>
  <div class="prose mt-m muted"><p>Founded in 1995 by experienced industry professionals, IFM brings more than three decades of practical training to Bengaluru's creative community. From its studio on Church Street, the institute has developed acting, modelling and film-making programmes built around mentorship and hands-on work.</p><p>IFM alumni have gone on to work as actors, directors, models and fashion professionals, with students progressing into South Indian cinema, brand campaigns and runway shows.</p><p>Today IFM is an acting academy, a film training institute in Bangalore and a modeling academy in Bangalore under one roof. Explore our <a class="gold" href="acting-classes-bangalore.html">acting classes</a>, <a class="gold" href="film-academy-bangalore.html">film making courses</a>, <a class="gold" href="modeling-courses-bangalore.html">ramp walk and modeling classes</a>, or our <a class="gold" href="modeling-agency-bangalore.html">modeling agency</a>.</p></div></div>
 <img class="ratio-45" src="assets/fig/g-lineup.webp" alt="An IFM modelling batch" loading="lazy" style="object-position:50% 14%">
</div></section>
<section class="sec--tight sec--ink" style="padding-block:72px"><div class="wrap stats">
 <div class="stat"><b>1995</b><span>Founded</span></div>
 <div class="stat"><b data-count="5000" data-suffix="+">5,000+</b><span>Students trained</span></div>
 <div class="stat"><b data-count="3000" data-suffix="+">3,000+</b><span>Models from IFM</span></div>
 <div class="stat"><b data-count="300" data-suffix="+">300+</b><span>Lead actors from IFM</span></div>
</div></section>
<section class="sec"><div class="wrap grid g2">
 <div class="card"><h2 class="h3 gold">Vision</h2><p class="big-quote mt-s" style="color:#fff">A world where anyone pursuing acting, modelling or film direction can access high-quality education and training.</p></div>
 <div class="card"><h2 class="h3 gold">Mission</h2><p class="big-quote mt-s" style="color:#fff">To help talented people grow as artists, models and directors by encouraging creativity and teaching the skills the industry needs.</p></div>
</div></section>
<section class="sec sec--gold"><div class="wrap"><h2 class="h2">How IFM<br>is different</h2><div class="grid g4 mt-l">{pl}</div></div></section>
<section class="sec sec--gold" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2 class="h2">Meet your<br>mentors</h2><p>Learn from those who know the industry.</p></div>{mentors_grid()}</div></section>
<section class="sec"><div class="wrap split">
 <div><h2 class="h2">Visit the<br>studio</h2><p class="lead mt-s">{ADDR}</p><p class="muted mt-s">{HOURS}</p><div class="flex mt-m"><a class="btn btn--cta" href="contact.html#enquire">Book a visit</a><a class="btn btn--ghost" href="{MAPS}" target="_blank" rel="noopener">Get directions</a></div></div>
 <iframe class="map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Map to IFM Film Institute" src="https://www.google.com/maps?q=12.9754,77.6030&z=16&output=embed"></iframe>
</div></section>
<section class="sec sec--ink"><div class="wrap split split--top"><h2 class="h2">About IFM<br>FAQs</h2>{faq(fq)}</div></section>
{spotlight('about')}
</main>'''
    return head('acting-academy-bangalore.html',faqs=fq) + header('acting-academy-bangalore.html') + body + footer()
PAGES['acting-academy-bangalore.html'] = about

# ---------------------------------------------------------------- LIFE @ IFM
def life():
    acts = [(1,'Camera handling','film','50% 24%','Ys48-O2Wo1I'),(2,'Scene work','acting','50% 22%','7VYEHO-ifow'),(3,'Clapboard to cut','film','50% 34%','0EsGZ_JVpUU'),(4,'Runway rehearsal','modelling','50% 22%','2i-IQnqiJzs'),(5,'Catwalk practice','modelling','50% 42%','uY93_-jjFm0'),(6,'Expression session','acting','50% 14%','QPGF6gRd66w'),(7,'Group grooming','modelling','50% 14%','qIjZbe-cfx4')]
    grid = ''.join(f'<div data-cat="{c}">{vcard(f"class-{n}.webp", t, vid=v, pos=p)}</div>' for n,t,c,p,v in acts)
    grid = grid.replace('class="vcard"','class="vcard" style="width:100%;margin:0"')
    prods = ''.join(yt(i,t) for i,t in [('hVFxa3XZjjk','Kedi Nan Maklu'),('RG0Ofwk9qgY','Manu'),('fTuM0YxwBpY','Ayyo Paapa Karate Uncle'),('p5MYvHdy2gA','Blood'),('1PcKF-ib4D0','Antibiotic'),('fuVJVAeRaB8','You and Me, trailer')])
    chips = ''.join(f'<button type="button" class="chip" data-vcat="{c}" aria-pressed="{"true" if c == "all" else "false"}">{t}</button>' for c,t in [('all','All'),('films','Short films'),('acting','Acting &amp; film classes'),('modelling','Modeling classes'),('shows','Shows &amp; pageants'),('stories','Student stories'),('news','In the news')])
    library = f'''<section class="sec" id="videos"><div class="wrap">
 <div class="sec-head"><h2 class="h2">All our<br>videos</h2><p>Browse the IFM YouTube channel by topic.</p></div>
 <div class="chips" role="group" aria-label="Filter videos">{chips}</div>
 <p class="muted vlib__count" aria-live="polite"></p>
 <div class="vlib" id="vlib"></div>
 <noscript><p>Turn on JavaScript to browse the videos here, or <a class="gold" href="{YT}">watch them on YouTube</a>.</p></noscript>
 <p class="center mt-l"><button type="button" class="btn btn--ghost" id="vlib-more" hidden>Show more videos</button></p>
</div></section>
<script src="assets/js/videos.js?v=1" defer></script>'''
    body = f'''<main id="main">
{phero('Life<br>@IFM','From classrooms to camera rolls — a look inside the studio, the sets and the stages where IFM students learn.',['Life @IFM'],'course-direction.webp','Classroom activities',pos='50% 36%')}
<section class="sec"><div class="wrap">
 <div class="sec-head"><h2 class="h2">Inside the<br>classroom</h2><p>Practical sessions, on-camera training, film making exercises and rehearsals.</p></div>
 <div class="chips" data-filter-group="#act-grid" role="group" aria-label="Filter activities"><button class="chip" data-filter="all" aria-pressed="true">All</button><button class="chip" data-filter="acting" aria-pressed="false">Acting</button><button class="chip" data-filter="modelling" aria-pressed="false">Modelling</button><button class="chip" data-filter="film" aria-pressed="false">Film making</button></div>
 <div class="grid g4" id="act-grid">{grid}</div>
</div></section>
<section class="sec sec--ink" id="productions"><div class="wrap">
 <div class="sec-head"><h2 class="h2">Stories created.<br>Talent discovered.</h2><p>Short films made with IFM students.</p></div>
 <div class="grid g2">{prods}</div>
 <p class="center mt-m"><a class="btn btn--ghost" href="#videos">See all our videos</a></p>
</div></section>
{library}
<section class="sec"><div class="wrap grid g3">
 <a class="card" href="runway-shows.html"><span class="icon">{I['hanger']}</span><h3 class="h3">Runway shows</h3><p>Panache Fashion Week and the grand finale.</p></a>
 <a class="card" href="gallery.html"><span class="icon">{I['camera']}</span><h3 class="h3">Gallery</h3><p>Shoots, shows and award nights.</p></a>
 <a class="card" href="our-stars.html"><span class="icon">{I['star']}</span><h3 class="h3">Our Alumni &amp; Stars</h3><p>Alumni in lead roles and campaigns.</p></a>
</div></section>
{spotlight('life')}
</main>'''
    return head('life-at-ifm.html','Life @IFM — Classroom Activities & Student Productions | IFM','Inside IFM Film Institute: acting, modelling and film making classroom activities, student short films and productions in Bengaluru.') + header('life-at-ifm.html') + body + footer()
PAGES['life-at-ifm.html'] = life

# ---------------------------------------------------------------- RUNWAY
def runway():
    vids = ''.join(yt(i,t) for i,t in [('4sEHGAPXHzI','Panache Summer Runway'),('tweUdn1CY34','Akshara Haasan at Panache'),('3UYTVfc6vTk','Panache fashion week'),('LLrY2bJmq_c','Panache runway show'),('8abvSsd03Ok','Panache Summer Runway highlights'),('yI84Y_O7PUQ','Course completion award show'),('y7ZSTCn3dbg','IFM Mister India Supermodel 2026'),('WabncZXjwhQ','IFM Mister Teen Supermodel 2026')])
    imgs = [('assets/fig/g-runway.webp','Panache grand finale'),('assets/img/gal-panache-gown.webp','Panache runway'),('assets/img/gal-white-gown.webp','Runway couture'),('assets/img/class-7.webp','Runway lineup'),('assets/img/gal-rehearsal.webp','Runway rehearsal'),('assets/img/gal-crown.webp','Crowning ceremony')]
    g = ''.join(f'<a href="{src}" data-lightbox="runway"><img src="{src}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></a>' for src,cap in imgs)
    body = f'''<main id="main">
{phero('Runway<br>Shows','The IFM Runway Series — Panache Fashion Week — is where our models make their debut, in front of designers, stylists, buyers and media.',['Life @IFM','Runway Shows'],'assets/fig/g-runway.webp','IFM Runway Series',f'<a class="btn btn--cta" href="contact.html?course=female-modelling#enquire">Walk the next show</a>',pos='50% 24%')}
<section class="sec"><div class="wrap split">
 <div><h2 class="h2">Panache<br>Summer Runway</h2><div class="prose mt-m muted"><p>IFM's runway shows span everything from haute couture to avant-garde streetwear, and bring together established and emerging designers with models of different backgrounds and body types.</p><p>For students, the show is the finale of the modelling course — a 5-star venue, professional hair and make-up, designer costumes, media coverage and a crowning ceremony.</p></div></div>
 <img class="ratio-169" src="assets/img/prod-2.webp" alt="Panache Summer Runway 2022 stage" loading="lazy" style="object-position:50% 15%">
</div></section>
<section class="sec sec--gold"><div class="wrap"><div class="sec-head"><h2 class="h2">On show night<br>every model gets</h2></div>
 <div class="finale">{''.join(f'<div><b>{n:02d}</b><p>{t}</p></div>' for n,t in enumerate(['A 5-star luxury hotel venue','Make-up &amp; hairstyling','Designer costumes','Print &amp; electronic media coverage','Event stills &amp; video footage','After-show dinner party','Crown or tiara, sash, suit brooch &amp; trophy','Industry networking'],1))}</div>
</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2 class="h2">Watch the<br>shows</h2></div><div class="grid g2">{vids}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="masonry">{g}</div></div></section>
{spotlight('runway')}
</main>'''
    return head('runway-shows.html','IFM Runway Shows — Panache Fashion Week, Bengaluru | IFM','IFM Runway Series — Panache Fashion Week in Bengaluru: the grand-finale show for IFM modelling students, with designers, media and a crowning ceremony.') + header('runway-shows.html') + body + footer()
PAGES['runway-shows.html'] = runway

# ---------------------------------------------------------------- STARS
def stars():
    testi = ''.join(vcard(im, cap, vid=v, pos='50% 14%') for im,cap,v in STORIES)
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    alumni_dir = os.path.join(root, 'assets', 'alumina')
    excluded_media = {
        'Bengaluru-Srinidhi.jpg',
        'divya-suresh-rao.png',
        'divyasuresh.official.png',
        'chinmayee_ee_mentor_alumina.png',
        'ninasam_sada_rai.png',
        'dr.ananya.19.png',
        'aditi.gorle.png',
    }
    media = sorted(name for name in os.listdir(alumni_dir)
                   if os.path.isfile(os.path.join(alumni_dir, name))
                   and os.path.splitext(name)[1].lower() in ('.png', '.jpg', '.jpeg', '.webp')
                   and name not in excluded_media)
    featured = [
        'virat-2.png',
        'ranjani-raghavan.png',
        'ranga.png',
        'dk-1.png',
        'mangaru-male2-1.png',
        'manster-mind-1.png',
    ]
    ordered_media = [name for name in featured if name in media]
    ordered_media.extend(name for name in media if name not in ordered_media)
    labels = {
        'virat-2.png': 'Virat',
        'ranjani-raghavan.png': 'Ranjani Raghavan',
        'ranga.png': 'Ranga',
        'dk-1.png': 'DK',
        'mangaru-male2-1.png': 'Mungaru Male 2',
        'manster-mind-1.png': 'Master Mind',
    }
    wall_items = ''.join(
        f'<a class="alumni-wall__item" href="assets/alumina/{quote(name)}" data-lightbox="alumni-wall"><img src="assets/alumina/{quote(name)}" alt="{html_escape(labels.get(name, os.path.splitext(name)[0].replace("_", " ").replace("-", " ").title()), quote=True)}" loading="lazy" decoding="async"></a>'
        for name in ordered_media
    )
    body = f'''<main id="main">
{phero('Our Alumni<br>&amp; Stars','From the halls of IFM to the limelight of South Indian cinema — our students in lead roles, campaigns and on the runway.',['Our Alumni &amp; Stars'],'assets/fig/star-chinmayee.webp','Alumni',pos='50% 18%')}
<section class="sec sec--gold"><div class="wrap">{stars_block()}</div></section>
<section class="sec sec--ink" aria-labelledby="star-wall-title"><div class="wrap">
 <div class="sec-head">
  <div><span class="tag stars-wall__tag">THE IFM ALUMNI WALL</span><h2 class="h2 mt-s" id="star-wall-title">Faces of<br>IFM</h2></div>
  <p>Portraits, shoots and moments from the IFM community.</p>
 </div>
 <div class="alumni-wall" aria-label="IFM alumni photos">{wall_items}</div>
</div></section>
<section class="sec--tight" style="padding-block:72px"><div class="wrap stats">
 <div class="stat"><b data-count="300" data-suffix="+">300+</b><span>Lead actors from IFM</span></div>
 <div class="stat"><b data-count="3000" data-suffix="+">3,000+</b><span>Models from IFM</span></div>
 <div class="stat"><b data-count="500" data-suffix="+">500+</b><span>Brand collaborations</span></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap sec-head"><h2 class="h2">In their<br>own words</h2><p>Video stories from IFM students and alumni.</p></div>{carousel(testi)}</section>
<section class="sec sec--ink"><div class="wrap split split--top">
 <div><h2 class="h2">Trained at IFM?<br>Get featured.</h2><p class="lead mt-s">Share your latest film, show or campaign and we'll add you to the IFM Stars wall.</p></div>
 <div class="panel">
  <form class="form" data-form="alumni" novalidate>
   {field('name','Full name',ph='Your name',auto='name').replace('{fid}','al')}
   {field('phone','Phone','tel',ph='10-digit mobile',auto='tel').replace('{fid}','al')}
   <div class="field"><label for="f-course-al">Course at IFM <span class="req">*</span></label><select class="select" id="f-course-al" name="course" required>{course_options()}</select><span class="err"></span></div>
   {field('batch_year','Batch year','text',req=False,ph='e.g. 2019').replace('{fid}','al')}
   {field('message','Your work — films, shows, brands, links','textarea',ph='Titles, roles, Instagram or IMDb links',full=True).replace('{fid}','al')}
   <div class="field full"><label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I'm happy for IFM to feature my name, photo and work.</span></label><span class="err"></span></div>
   <div class="full"><button class="btn btn--gold" type="submit">Submit my work</button></div>
  </form>
  <div class="form-success" role="status"><h3 class="h3">Thanks — we'll be in touch.</h3><p data-wa-note hidden class="form-note">WhatsApp has opened with your details.</p></div>
 </div>
</div></section>
{spotlight('stars')}
</main>'''
    return head('our-stars.html','Our Alumni & Stars — IFM Alumni in Films, Shows & Campaigns | IFM','Meet IFM Film Institute alumni: actors and models who trained in Bengaluru and went on to lead roles in South Indian cinema, brand campaigns and runways.') + header('our-stars.html') + body + footer()
PAGES['our-stars.html'] = stars

# ---------------------------------------------------------------- GALLERY
def gallery():
    items = [('assets/fig/g-award.webp','events','Award night'),('assets/fig/g-lineup.webp','modelling','Modelling batch'),('assets/img/gal-red-gown.webp','modelling','Portfolio shoot'),('assets/fig/g-ipl.webp','events','Brand event'),('assets/img/gal-panache-gown.webp','runway','Panache runway'),('assets/fig/g-black.webp','modelling','Portfolio shoot'),('assets/fig/g-runway.webp','runway','Grand finale'),('assets/img/gal-white-gown.webp','runway','Runway'),('assets/img/gal-rehearsal.webp','classroom','Runway rehearsal'),('assets/img/class-7.webp','classroom','Catwalk practice'),('assets/img/gal-lion.webp','modelling','Portfolio shoot'),('assets/img/gal-press.webp','events','Media coverage'),('assets/img/gal-crown.webp','runway','Crowning ceremony'),('assets/img/gal-purple.webp','modelling','Portfolio shoot'),('assets/img/gal-tux.webp','modelling','Portfolio shoot'),('assets/img/gal-floral.webp','modelling','Portfolio shoot'),('assets/img/class-1.webp','classroom','Camera class'),('assets/img/class-3.webp','classroom','On set'),('assets/img/gal-rehearsal-2.webp','classroom','Acting class'),('assets/img/prod-1.webp','events','Student production')]
    g = ''.join(f'<a href="{src}" data-lightbox="gal" data-cat="{c}"><img src="{src}" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></a>' for src,c,t in items)
    body = f'''<main id="main">
{phero('Moments that<br>tell our story','Runways, portfolio shoots, award nights and the everyday work of the studio.',['Gallery'],'assets/fig/g-award.webp','IFM Gallery',pos='50% 18%')}
<section class="sec"><div class="wrap">
 <div class="chips" data-filter-group="#gal" role="group" aria-label="Filter gallery"><button class="chip" data-filter="all" aria-pressed="true">All</button><button class="chip" data-filter="runway" aria-pressed="false">Runway</button><button class="chip" data-filter="modelling" aria-pressed="false">Portfolio</button><button class="chip" data-filter="events" aria-pressed="false">Events &amp; media</button><button class="chip" data-filter="classroom" aria-pressed="false">Classroom</button></div>
 <div class="masonry" id="gal">{g}</div>
 <p class="center mt-l"><a class="btn btn--ghost" href="{IG_MAIN}" target="_blank" rel="noopener">More on Instagram</a></p>
</div></section>
{spotlight('gallery')}
</main>'''
    return head('gallery.html','Gallery — Runway, Shoots & Events | IFM Film Institute','Photos from IFM Film Institute: Panache Fashion Week runways, portfolio shoots, award nights, media coverage and classroom sessions.') + header('gallery.html') + body + footer()
PAGES['gallery.html'] = gallery

# ---------------------------------------------------------------- CLIENTS
def casting_form(fid):
    return f'''<form class="form" data-form="casting" novalidate>
   {field('name','Your name',ph='Full name',auto='name').replace('{fid}',fid)}
   {field('company','Company / production',ph='Brand, agency or studio').replace('{fid}',fid)}
   {field('phone','Phone','tel',ph='10-digit mobile',auto='tel').replace('{fid}',fid)}
   {field('email','Work email','email',ph='you@company.com',auto='email').replace('{fid}',fid)}
   <div class="field"><label for="f-project-{fid}">Project type <span class="req">*</span></label><select class="select" id="f-project-{fid}" name="project" required><option value="">Select</option><option>Feature film</option><option>Web series / OTT</option><option>TV serial</option><option>Ad film / TVC</option><option>Print / catalogue</option><option>Runway / event</option></select><span class="err"></span></div>
   {field('date','Shoot date','date',req=False).replace('{fid}',fid)}
   {field('talent','Talent needed','textarea',ph='Roles, gender, age range, languages, look, number of people',full=True).replace('{fid}',fid)}
   <div class="field full"><label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree to be contacted about this brief.</span></label><span class="err"></span></div>
   <div class="full"><button class="btn btn--gold" type="submit">Send casting brief</button></div>
  </form>
  <div class="form-success" role="status"><h3 class="h3">Brief received.</h3><p>Our casting team will reply with profiles shortly.</p><p data-wa-note hidden class="form-note">WhatsApp has opened with your brief filled in.</p></div>'''

def clients():
    allogos = LOGOS + [('l-tnit','TNIT Awards'),('l-toi','The Times of India')]
    wall = ''.join(f'<div><img src="assets/logos/{f}.webp" alt="{a}" loading="lazy"></div>' for f,a in allogos)
    body = f'''<main id="main">
{phero('Brands<br>&amp; Media','The platforms, brands and productions IFM talent has worked with — and how to cast from us.',[('acting-academy-bangalore.html','About'),'Brands &amp; Media'],'assets/fig/g-ipl.webp','Our clients',f'<a class="btn btn--gold" href="#cast">Cast IFM talent</a>',pos='50% 16%')}
<section class="sec--tight" style="padding-block:72px"><div class="wrap stats">
 <div class="stat"><b data-count="3000" data-suffix="+">3,000+</b><span>Models from IFM</span></div>
 <div class="stat"><b data-count="500" data-suffix="+">500+</b><span>Brand collaborations</span></div>
 <div class="stat"><b data-count="300" data-suffix="+">300+</b><span>Lead actors from IFM</span></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2 class="h2">Brands we've<br>worked with</h2><p>Fashion weeks, model hunts, award shows, production houses and press.</p></div><div class="logos">{wall}</div></div></section>
<section class="sec sec--ink" id="cast"><div class="wrap split split--top">
 <div><h2 class="h2">Cast IFM<br>talent</h2><p class="lead mt-s">Need actors, models or kids for a film, ad, catalogue or show? Tell us the brief and we'll share profiles.</p><ul class="ticks mt-m"><li>Actors for films, web series &amp; TV</li><li>Models for runway, print &amp; campaigns</li><li>Kids &amp; teen talent</li><li>Event and promotional talent</li></ul></div>
 <div class="panel">
  {casting_form('ca')}
 </div>
</div></section>
{spotlight('clients')}
</main>'''
    return head('clients.html','Brands & Media — Clients of IFM Film Institute | Cast IFM Talent','Brands, fashion weeks and productions IFM talent has worked with. Brands and productions can send a casting brief for actors, models and kids.') + header('clients.html') + body + footer()
PAGES['clients.html'] = clients

# ---------------------------------------------------------------- BLOG
POSTS = [
 ('Top Acting Classes in Bangalore','2026-10-05','acting','Acting','Build performance skills and prepare for auditions through practical acting training.','top-acting-classes-in-bangalore-3/','assets/img/course-acting.webp'),
 ('Acting Classes in Bangalore','2026-10-05','acting','Acting','A first look at developing confidence, technique and performance for the screen.','acting-classes-in-bangalore-4/','assets/img/testi-1.webp'),
 ('Film Institute in Bangalore','2026-10-02','film','Film Making','Explore practical training across acting, direction, filmmaking and screen performance.','film-institute-in-bangalore/','assets/img/course-filmmaking.webp'),
 ('Film Acting School in Bangalore','2026-09-29','acting','Acting','A guide to film acting training and taking the first steps toward a screen career.','film-acting-school-in-bangalore/','assets/img/course-acting.webp'),
 ('Best Film School in Bangalore','2026-07-20','film','Film Making','A beginner\'s guide to choosing a film school and starting a career in the industry.','film-school-in-bangalore/','assets/img/course-filmmaking.webp'),
 ('Acting School in Bangalore','2026-07-15','acting','Acting','What professional acting training at IFM looks like and who it is designed for.','acting-school-in-bangalore-4/','assets/img/course-acting.webp'),
 ('Modelling Agency in Bangalore','2026-07-11','modelling','Modelling','An introduction to modelling opportunities and building a professional portfolio.','modelling-agency-in-bangalore-2/','assets/img/course-modelling.webp'),
 ('Best Film Acting Course in Bangalore','2026-06-14','acting','Acting','What to look for in a film acting course, with a student short-film showcase.','best-film-acting-course-in-bangalore/','assets/img/course-acting.webp'),
 ('#1 Top Modeling Institute in Bangalore','2026-06-11','modelling','Modelling','A look at modelling training, portfolio development and industry preparation.','1-top-modeling-institute-in-bangalore/','assets/img/course-modelling.webp')
]
def blog():
    import datetime
    cards = ''.join(f'<a class="post rv" data-cat="{c}" href="https://ifmfilminstitute.in/{u}"><div class="post__img"><img src="{img}" alt="" loading="lazy"></div><div class="post__body"><span class="post__cat">{cl}</span><h3>{t}</h3><p class="muted" style="font-size:14px">{e}</p><time datetime="{d}">{datetime.date.fromisoformat(d).strftime("%d %b %Y")}</time><span class="post__read">Read full article</span></div></a>' for t,d,c,cl,e,u,img in POSTS)
    body = f'''<main id="main">
{phero('Career<br>guides','Advice on acting, modelling and film making careers — from choosing a school to your first audition.',[('acting-academy-bangalore.html','About'),'Blog'],'assets/fig/cr-3.webp','IFM Blog',pos='50% 16%')}
<section class="sec"><div class="wrap">
 <div class="chips" data-filter-group="#posts" role="group" aria-label="Filter posts"><button class="chip" data-filter="all" aria-pressed="true">All</button><button class="chip" data-filter="acting" aria-pressed="false">Acting</button><button class="chip" data-filter="modelling" aria-pressed="false">Modelling</button><button class="chip" data-filter="film" aria-pressed="false">Film making</button></div>
 <div class="grid g3" id="posts">{cards}</div>
 <p class="note mt-l">These are recent articles from IFM's existing blog archive. The full 32-page archive remains available online while additional posts are migrated.</p>
 <p class="center mt-m"><a class="btn btn--ghost" href="https://ifmfilminstitute.in/blog-career-building-modelling-acting-ifm/" target="_blank" rel="noopener">Browse the full blog archive</a></p>
</div></section>
{spotlight('blog')}
</main>'''
    return head('blog.html','Blog — Acting, Modelling & Film Making Career Guides | IFM','Career guides from IFM Film Institute on acting classes, modelling agencies and film schools in Bengaluru.') + header('blog.html') + body + footer()
PAGES['blog.html'] = blog

# ---------------------------------------------------------------- CONTACT
def contact():
    contact_faqs = [
        ('Which courses can I ask about?','IFM offers film and screen acting, female and male modelling, kids and teen modelling, film making, film direction, and a short-format film making workshop.'),
        ('How long are the courses?','Regular batches are typically 4 months and weekend batches 6 months. The workshop schedule is announced separately.'),
        ('Where is IFM located?','The institute is at ' + ADDR + '. Use the map on this page for directions.'),
        ('How can I get fees and upcoming batch dates?','Send the call-back form or contact IFM by phone or WhatsApp. A counsellor will share current fees, batch dates and course details.'),
        ('Can children join a modelling course?','The kids and teen modelling programme is for children aged 4 and above. A parent or guardian should make the enquiry.')
    ]
    step1 = f'''<div class="fstep">
 <div class="field full"><label for="f-course-ct">Which course are you interested in? <span class="req">*</span></label><select class="select" id="f-course-ct" name="course" required>{course_options()}</select><span class="err"></span></div>
 <div class="field full mt-s"><span style="font-size:12px;letter-spacing:.06em;color:#bdbdbd">Preferred batch</span><div class="radios mt-s"><label><input type="radio" name="batch" value="Regular (4 months)"><span>Regular · 4 months</span></label><label><input type="radio" name="batch" value="Weekend (6 months)"><span>Weekend · 6 months</span></label><label><input type="radio" name="batch" value="Not sure"><span>Not sure</span></label></div></div>
 <div class="field full mt-s"><span style="font-size:12px;letter-spacing:.06em;color:#bdbdbd">Experience</span><div class="radios mt-s"><label><input type="radio" name="experience" value="Beginner"><span>Beginner</span></label><label><input type="radio" name="experience" value="Some experience"><span>Some experience</span></label><label><input type="radio" name="experience" value="Working professional"><span>Working professional</span></label></div></div>
 <button class="btn btn--gold mt-m" type="button" data-next-step>Continue</button>
</div>'''
    step2 = f'''<div class="fstep" hidden><div class="form">
 {field('name','Full name',ph='Your full name',auto='name').replace('{fid}','ct')}
 {field('phone','Phone number','tel',ph='10-digit mobile',auto='tel').replace('{fid}','ct')}
 {field('email','Email ID','email',ph='you@example.com',auto='email').replace('{fid}','ct')}
 <div class="field"><label for="f-ctime">Best time to call</label><select class="select" id="f-ctime" name="contact_time"><option>Any time</option><option>Morning (10–1)</option><option>Afternoon (1–5)</option><option>Evening (5–8)</option></select></div>
 <div class="cond full" data-show-if="course=kids-teen-modelling" hidden><div class="form">{field('parent','Parent / guardian name',ph='Name',extra=' data-req').replace('{fid}','ct')}{field('age',"Child's age",'number',ph='Years',extra=' min="4" max="19" data-req').replace('{fid}','ct')}</div></div>
 {field('message','Message','textarea',req=False,ph='Tell us about your goals',full=True).replace('{fid}','ct')}
 <div class="hp" aria-hidden="true" style="position:absolute;left:-9999px"><input name="website" tabindex="-1" autocomplete="off"></div>
 <div class="field full"><label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree to be contacted by IFM on call, WhatsApp or email about my enquiry.</span></label><span class="err"></span></div>
 <div class="full flex"><button class="btn btn--ghost" type="button" data-prev-step>Back</button><button class="btn btn--cta" type="submit">Request a call back</button></div>
</div></div>'''
    body = f'''<main id="main">
{phero('Let\'s talk<br>about you','Call, WhatsApp or send an enquiry — our counsellors will help you pick the right course and batch.',['Contact'],'hero-stage.webp','Contact us',pos='50% 45%')}
<section class="sec" id="enquire"><div class="wrap split split--top contact-split">
 <div>
  <div class="cinfo">
   <a href="tel:{TEL}"><span class="icon">{I['phone']}</span><span><small>Call us</small><strong>{PHONE}</strong><br><span class="muted" style="font-size:13px">To enrol and learn about courses</span></span></a>
   <a href="https://wa.me/{WA}" target="_blank" rel="noopener"><span class="icon">{I['wa'].replace('<svg','<svg fill="currentColor"')}</span><span><small>WhatsApp</small><strong>{PHONE}</strong><br><span class="muted" style="font-size:13px">Get a quick brief on acting, modelling &amp; direction</span></span></a>
   <a href="mailto:{EMAIL}"><span class="icon">{I['mail']}</span><span><small>Email</small><strong>{EMAIL}</strong></span></a>
   <a href="{MAPS}" target="_blank" rel="noopener"><span class="icon">{I['pin']}</span><span><small>Studio</small><strong>{ADDR}</strong><br><span class="muted" style="font-size:13px">{HOURS}</span></span></a>
  </div>
  <iframe class="map mt-m" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Map to IFM Film Institute" src="https://www.google.com/maps?q=12.9754,77.6030&z=16&output=embed"></iframe>
 </div>
 <div class="panel">
  <h2 class="h3">Request a call back</h2><p class="muted mt-s" style="font-size:14px">Two quick steps. We'll call with fees, batch dates and answers.</p>
  <div class="steps-ind mt-m" aria-hidden="true"><span></span><span></span></div>
  <form data-form="contact" novalidate>{step1}{step2}</form>
  <div class="form-success" role="status"><h3 class="h3">Thank you — we'll call you soon.</h3><p>Our admissions team will reach out to talk through courses, fees and the next batch.</p><p class="form-note mt-s" data-wa-note hidden>We've also opened WhatsApp with your details filled in — just press send.</p></div>
 </div>
</div></section>
<section class="sec sec--ink" aria-labelledby="contact-faq-title"><div class="wrap split split--top">
 <div><h2 class="h2" id="contact-faq-title">Contact<br>FAQs</h2><p class="muted mt-s">Still have questions? <a class="gold" href="https://wa.me/{WA}" target="_blank" rel="noopener">Message us on WhatsApp</a>.</p></div>
 {faq(contact_faqs)}
</div></section>
</main>'''
    body = body.replace('<div class="steps-ind mt-m" aria-hidden="true"><span></span><span></span></div>\n  <form data-form="contact" novalidate>', '<form data-form="contact" novalidate><div class="steps-ind mt-m" aria-hidden="true"><span></span><span></span></div>')
    return head('contact.html','Contact IFM Film Institute — Church Street, Bengaluru','Contact IFM Film Institute: call or WhatsApp +91 96114 34987, email ifmfilminstitute@gmail.com, or visit 35, Church Gate, Church Street, Bengaluru 560001.',faqs=contact_faqs) + header('contact.html', solid=False) + body + footer()
PAGES['contact.html'] = contact

# ---------------------------------------------------------------- LEGAL + 404
def legal(fn, title, sections):
    s = ''.join(f'<h2 class="h3 mt-l gold">{h}</h2><p class="mt-s">{p}</p>' for h,p in sections)
    body = f'''<main id="main">{phero(title,'Last updated: [add date before launch]',[title],'stage-bg.webp')}<section class="sec"><div class="wrap prose" style="color:#cfcfcf"><p class="note">Draft for review by IFM\'s legal adviser before publishing.</p>{s}<p class="mt-l">Questions: <a class="gold" href="mailto:{EMAIL}">{EMAIL}</a> · {PHONE}</p></div></section></main>'''
    return head(fn, f'{title} | IFM Film Institute', f'{title} for IFM Film Institute, Bengaluru.') + header(fn, solid=True) + body + footer()
PAGES['privacy-policy.html'] = lambda: legal('privacy-policy.html','Privacy Policy',[
 ('What we collect','When you submit an enquiry, casting brief or newsletter sign-up we collect the details you enter — such as your name, phone number, email, course of interest and, for kids\' courses, a parent or guardian\'s name and the child\'s age.'),
 ('How we use it','To respond to your enquiry, share course, batch and fee information, and — if you opt in — send updates about batches, auditions and shows. We do not sell your data.'),
 ('WhatsApp and third parties','If you choose to continue on WhatsApp, your message is handled under WhatsApp\'s own terms. Embedded YouTube videos and Google Maps load only when used and are subject to those providers\' policies.'),
 ('Children','Enquiries for kids\' and teen courses must be made by a parent or guardian.'),
 ('Your choices','You can ask us to update or delete your details, or unsubscribe from updates, at any time by emailing us.')])
PAGES['terms.html'] = lambda: legal('terms.html','Terms & Conditions',[
 ('Courses','Course content, duration, batch timings and fees are confirmed in writing at enrolment and may be updated between batches.'),
 ('Fees and refunds','[Add IFM\'s fee payment, instalment and refund policy here.]'),
 ('Shoots, shows and media','Students may be photographed or filmed during classes, productions and shows. IFM may use this material to promote the institute. Tell us in writing if you wish to opt out.'),
 ('Placements','IFM provides audition and placement support; specific roles or work are not guaranteed.'),
 ('Conduct','Students are expected to behave professionally on campus, on set and at events.')])
def notfound():
    body = f'''<main id="main"><section class="hero" style="min-height:80svh"><div class="hero__bg"><img src="assets/img/stage-bg.webp" alt=""></div><div class="wrap"><span class="hero__script">Cut!</span><h1 class="display h1">Scene<br>not found</h1><p>The page you were looking for has moved or no longer exists.</p><div class="hero__actions"><a class="btn btn--white" href="index.html">Back to home</a><a class="btn btn--ghost" href="courses.html">See courses</a></div></div></section></main>'''
    return head('404.html','Page not found | IFM Film Institute','Page not found.') + header('', solid=True) + body + footer()
PAGES['404.html'] = notfound
