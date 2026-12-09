from partials import *
from pages_a import PAGES

# ---------------------------------------------------------------- ABOUT
def about():
    pillars = [('mask','Act in real films','Students act in films IFM produces, gaining on-set experience long before their first audition.'),
               ('clap','Direct real films','Direction students get materials and resources — and IFM produces films for them to direct.'),
               ('users','Industry mentors','Faculty are experienced, working professionals passionate about teaching and mentoring.'),
               ('award','A path after training','Auditions and placements for films, TV serials, ad shoots and runway shows.')]
    pl = ''.join(f'<article class="rv"><span class="icon">{I[ic]}</span><h3 class="h3 mt-s">{t}</h3><p class="mt-s" style="font-size:14.5px">{d}</p></article>' for ic,t,d in pillars)
    body = f'''<main id="main">
{phero('Where passion<br>meets purpose','IFM Film Institute — IFM Indian Film Makers — has trained actors, models and filmmakers in Bengaluru since 1995.',['About'],'gal-award.webp','About IFM')}
<section class="sec"><div class="wrap split">
 <div><p class="eyebrow">Our story</p><h2 class="h2 mt-s">25+ years of<br>making stars</h2>
  <div class="prose mt-m muted"><p>IFM was founded by a group of experienced industry professionals who wanted to create a space where aspiring artists could learn by doing. Since 1995 the institute has grown into a film institute, modelling school and acting academy under one roof on Church Street, off Brigade Road.</p><p>Our alumni have gone on to work as actors, directors, models and fashion professionals — and many of our students now play lead roles in South Indian cinema.</p></div></div>
 <img class="ratio-45" src="assets/img/gal-lineup.webp" alt="An IFM modelling batch" loading="lazy">
</div></section>
<section class="sec--tight sec--ink" style="padding-block:72px"><div class="wrap stats">
 <div class="stat"><b>1995</b><span>Founded</span></div>
 <div class="stat"><b data-count="5000" data-suffix="+">5,000+</b><span>Students trained</span></div>
 <div class="stat"><b data-count="3000" data-suffix="+">3,000+</b><span>Models from IFM</span></div>
 <div class="stat"><b data-count="300" data-suffix="+">300+</b><span>Lead actors from IFM</span></div>
</div></section>
<section class="sec"><div class="wrap grid g2">
 <div class="card"><p class="eyebrow">Vision</p><p class="big-quote mt-s" style="color:#fff">A world where anyone pursuing acting, modelling or film direction can access high-quality education and training.</p></div>
 <div class="card"><p class="eyebrow">Mission</p><p class="big-quote mt-s" style="color:#fff">To help talented people grow as artists, models and directors by encouraging creativity and teaching the skills the industry needs.</p></div>
</div></section>
<section class="sec sec--gold"><div class="wrap"><h2 class="h2">How IFM<br>is different</h2><div class="grid g4 mt-l">{pl}</div></div></section>
<section class="sec sec--gold" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2 class="h2">Meet your<br>mentors</h2><p>Learn from those who know the industry.</p></div>{mentors_grid()}</div></section>
<section class="sec"><div class="wrap split">
 <div><h2 class="h2">Visit the<br>studio</h2><p class="lead mt-s">{ADDR}</p><div class="flex mt-m"><a class="btn btn--cta" href="contact.html#enquire">Book a visit</a><a class="btn btn--ghost" href="{MAPS}" target="_blank" rel="noopener">Get directions</a></div></div>
 <iframe class="map" loading="lazy" title="Map to IFM Film Institute" src="https://www.google.com/maps?q=12.9754,77.6030&z=16&output=embed"></iframe>
</div></section>
{spotlight('about')}
</main>'''
    return head('About IFM Film Institute — Since 1995 | Bengaluru','IFM Film Institute (IFM Indian Film Makers) has trained actors, models and filmmakers in Bengaluru since 1995. Our story, vision, mentors and approach.','about.html','about-us-ifm-film-institute/') + header('about.html') + body + footer()
PAGES['about.html'] = about

# ---------------------------------------------------------------- LIFE @ IFM
def life():
    acts = [(1,'Camera handling','film'),(2,'Scene work','acting'),(3,'Clapboard to cut','film'),(4,'Runway rehearsal','modelling'),(5,'Catwalk practice','modelling'),(6,'Expression session','acting'),(7,'Group grooming','modelling')]
    grid = ''.join(f'<div data-cat="{c}">{vcard(f"class-{n}.webp", t)}</div>' for n,t,c in acts)
    grid = grid.replace('class="vcard"','class="vcard" style="width:100%;margin:0"')
    prods = ''.join(f'<div class="yt" data-id="{i}" data-title="IFM production"><button aria-label="Play video">{I["play"]}</button></div>' for i in ['4sEHGAPXHzI','LLrY2bJmq_c','tweUdn1CY34','3UYTVfc6vTk'])
    body = f'''<main id="main">
{phero('Life<br>@IFM','From classrooms to camera rolls — a look inside the studio, the sets and the stages where IFM students learn.',['Life @IFM'],'class-3.webp','Classroom activities')}
<section class="sec"><div class="wrap">
 <div class="sec-head"><h2 class="h2">Inside the<br>classroom</h2><p>Practical sessions, on-camera training, film making exercises and rehearsals.</p></div>
 <div class="chips" data-filter-group="#act-grid" role="group" aria-label="Filter activities"><button class="chip" data-filter="all" aria-pressed="true">All</button><button class="chip" data-filter="acting" aria-pressed="false">Acting</button><button class="chip" data-filter="modelling" aria-pressed="false">Modelling</button><button class="chip" data-filter="film" aria-pressed="false">Film making</button></div>
 <div class="grid g4" id="act-grid">{grid}</div>
</div></section>
<section class="sec sec--ink" id="productions"><div class="wrap">
 <div class="sec-head"><h2 class="h2">Stories created.<br>Talent discovered.</h2><p>Short films, web series and runway shows produced with IFM students.</p></div>
 <div class="grid g2">{prods}</div>
 <p class="center mt-m"><a class="btn btn--ghost" href="{YT}" target="_blank" rel="noopener">More on YouTube</a></p>
</div></section>
<section class="sec"><div class="wrap grid g3">
 <a class="card" href="runway-shows.html"><span class="icon">{I['hanger']}</span><h3 class="h3">Runway shows</h3><p>Panache Fashion Week and the grand finale.</p></a>
 <a class="card" href="gallery.html"><span class="icon">{I['camera']}</span><h3 class="h3">Gallery</h3><p>Shoots, shows and award nights.</p></a>
 <a class="card" href="our-stars.html"><span class="icon">{I['star']}</span><h3 class="h3">Our stars</h3><p>Alumni in lead roles and campaigns.</p></a>
</div></section>
{spotlight('life')}
</main>'''
    return head('Life @IFM — Classroom Activities & Student Productions | IFM','Inside IFM Film Institute: acting, modelling and film making classroom activities, student short films and productions in Bengaluru.','life-at-ifm.html','classroom-activities/') + header('life-at-ifm.html') + body + footer()
PAGES['life-at-ifm.html'] = life

# ---------------------------------------------------------------- RUNWAY
def runway():
    vids = ''.join(f'<div class="yt rv" data-id="{i}" data-title="IFM runway show"><button aria-label="Play video">{I["play"]}</button></div>' for i in ['4sEHGAPXHzI','tweUdn1CY34','3UYTVfc6vTk','LLrY2bJmq_c'])
    imgs = ['gal-runway-finale','gal-panache-gown','gal-white-gown','gal-catwalk','gal-rehearsal','gal-crown']
    g = ''.join(f'<a href="assets/img/{i}.webp" data-lightbox="runway"><img src="assets/img/{i}.webp" alt="IFM runway show" loading="lazy"></a>' for i in imgs)
    body = f'''<main id="main">
{phero('Runway<br>Shows','The IFM Runway Series — Panache Fashion Week — is where our models make their debut, in front of designers, stylists, buyers and media.',['Life @IFM','Runway Shows'],'gal-runway-finale.webp','IFM Runway Series',f'<a class="btn btn--cta" href="contact.html?course=female-modelling#enquire">Walk the next show</a>')}
<section class="sec"><div class="wrap split">
 <div><p class="eyebrow">Panache Fashion Week</p><h2 class="h2 mt-s">Panache<br>Summer Runway</h2><div class="prose mt-m muted"><p>IFM's runway shows span everything from haute couture to avant-garde streetwear, and bring together established and emerging designers with models of different backgrounds and body types.</p><p>For students, the show is the finale of the modelling course — a 5-star venue, professional hair and make-up, designer costumes, media coverage and a crowning ceremony.</p></div></div>
 <img class="ratio-43" src="assets/img/prod-2.webp" alt="Panache Summer Runway 2022 stage" loading="lazy">
</div></section>
<section class="sec sec--gold"><div class="wrap"><div class="sec-head"><h2 class="h2">On show night<br>every model gets</h2></div>
 <div class="finale">{''.join(f'<div><b>{n:02d}</b><p>{t}</p></div>' for n,t in enumerate(['A 5-star luxury hotel venue','Make-up &amp; hairstyling','Designer costumes','Print &amp; electronic media coverage','Event stills &amp; video footage','After-show dinner party','Crown or tiara, sash, suit brooch &amp; trophy','Industry networking'],1))}</div>
</div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2 class="h2">Watch the<br>shows</h2></div><div class="grid g2">{vids}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="masonry">{g}</div></div></section>
{spotlight('runway')}
</main>'''
    return head('IFM Runway Shows — Panache Fashion Week, Bengaluru | IFM','IFM Runway Series — Panache Fashion Week in Bengaluru: the grand-finale show for IFM modelling students, with designers, media and a crowning ceremony.','runway-shows.html','ifm-runway-shows/') + header('runway-shows.html') + body + footer()
PAGES['runway-shows.html'] = runway

# ---------------------------------------------------------------- STARS
def stars():
    testi = ''.join(vcard(f'testi-{n}.webp', 'Student story') for n in range(1,6))
    body = f'''<main id="main">
{phero('Our<br>Stars','From the halls of IFM to the limelight of South Indian cinema — our students in lead roles, campaigns and on the runway.',['Our Stars'],'star-chinmayee.webp','Alumni')}
<section class="sec sec--gold"><div class="wrap">{stars_block()}</div></section>
<section class="sec--tight" style="padding-block:72px"><div class="wrap stats">
 <div class="stat"><b data-count="300" data-suffix="+">300+</b><span>Lead actors from IFM</span></div>
 <div class="stat"><b data-count="3000" data-suffix="+">3,000+</b><span>Models from IFM</span></div>
 <div class="stat"><b data-count="500" data-suffix="+">500+</b><span>Brand collaborations</span></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap sec-head"><h2 class="h2">In their<br>own words</h2><p>Video stories from IFM students and alumni.</p></div>{carousel(testi)}</section>
<section class="sec sec--ink"><div class="wrap split split--top">
 <div><p class="eyebrow">Alumni</p><h2 class="h2 mt-s">Trained at IFM?<br>Get featured.</h2><p class="lead mt-s">Share your latest film, show or campaign and we'll add you to the IFM Stars wall.</p></div>
 <div class="panel">
  <form class="form" data-form="alumni" novalidate>
   {field('name','Full name',ph='Your name',auto='name').replace('{fid}','al')}
   {field('phone','Phone','tel',ph='10-digit mobile',auto='tel').replace('{fid}','al')}
   <div class="field"><label for="f-course-al">Course at IFM <span class="req">*</span></label><select class="select" id="f-course-al" name="course" required>{course_options()}</select><span class="err"></span></div>
   {field('city','Batch year','text',req=False,ph='e.g. 2019').replace('{fid}','al')}
   {field('message','Your work — films, shows, brands, links','textarea',ph='Titles, roles, Instagram or IMDb links',full=True).replace('{fid}','al')}
   <div class="field full"><label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I'm happy for IFM to feature my name, photo and work.</span></label><span class="err"></span></div>
   <div class="full"><button class="btn btn--gold" type="submit">Submit my work</button></div>
  </form>
  <div class="form-success" role="status"><h3 class="h3">Thanks — we'll be in touch.</h3><p data-wa-note hidden class="form-note">WhatsApp has opened with your details.</p></div>
 </div>
</div></section>
{spotlight('stars')}
</main>'''
    return head('Our Stars — IFM Alumni in Films, Shows & Campaigns | IFM','Meet IFM Film Institute alumni: actors and models who trained in Bengaluru and went on to lead roles in South Indian cinema, brand campaigns and runways.','our-stars.html','meet-ifms-stars/') + header('our-stars.html') + body + footer()
PAGES['our-stars.html'] = stars

# ---------------------------------------------------------------- GALLERY
def gallery():
    items = [('gal-award','events','Award night'),('gal-lineup','modelling','Modelling batch'),('gal-red-gown','modelling','Portfolio shoot'),('gal-ipl','events','Brand event'),('gal-panache-gown','runway','Panache runway'),('gal-black-dress','modelling','Portfolio shoot'),('gal-runway-finale','runway','Grand finale'),('gal-white-gown','runway','Runway'),('gal-rehearsal','classroom','Runway rehearsal'),('gal-catwalk','classroom','Catwalk practice'),('gal-lion','modelling','Portfolio shoot'),('gal-press','events','Media coverage'),('gal-crown','runway','Crowning ceremony'),('gal-purple','modelling','Portfolio shoot'),('gal-tux','modelling','Portfolio shoot'),('gal-floral','modelling','Portfolio shoot'),('class-1','classroom','Camera class'),('class-3','classroom','On set'),('gal-rehearsal-2','classroom','Acting class'),('prod-1','events','Student production')]
    g = ''.join(f'<a href="assets/img/{i}.webp" data-lightbox="gal" data-cat="{c}"><img src="assets/img/{i}.webp" alt="{t}" loading="lazy"><figcaption>{t}</figcaption></a>' for i,c,t in items)
    body = f'''<main id="main">
{phero('Moments that<br>tell our story','Runways, portfolio shoots, award nights and the everyday work of the studio.',['Gallery'],'gal-award.webp','IFM Gallery')}
<section class="sec"><div class="wrap">
 <div class="chips" data-filter-group="#gal" role="group" aria-label="Filter gallery"><button class="chip" data-filter="all" aria-pressed="true">All</button><button class="chip" data-filter="runway" aria-pressed="false">Runway</button><button class="chip" data-filter="modelling" aria-pressed="false">Portfolio</button><button class="chip" data-filter="events" aria-pressed="false">Events &amp; media</button><button class="chip" data-filter="classroom" aria-pressed="false">Classroom</button></div>
 <div class="masonry" id="gal">{g}</div>
 <p class="center mt-l"><a class="btn btn--ghost" href="{IG_MAIN}" target="_blank" rel="noopener">More on Instagram</a></p>
</div></section>
{spotlight('gallery')}
</main>'''
    return head('Gallery — Runway, Shoots & Events | IFM Film Institute','Photos from IFM Film Institute: Panache Fashion Week runways, portfolio shoots, award nights, media coverage and classroom sessions.','gallery.html','gallery/') + header('gallery.html') + body + footer()
PAGES['gallery.html'] = gallery

# ---------------------------------------------------------------- CLIENTS
def clients():
    allogos = LOGOS + [('l-tnit','TNIT Awards'),('l-acfa','ACFA Awards'),('l-toi','The Times of India')]
    wall = ''.join(f'<div><img src="assets/logos/{f}.webp" alt="{a}" loading="lazy"></div>' for f,a in allogos)
    body = f'''<main id="main">
{phero('Brands<br>&amp; Media','The platforms, brands and productions IFM talent has worked with — and how to cast from us.',[('about.html','About'),'Brands &amp; Media'],'gal-ipl.webp','Our clients',f'<a class="btn btn--gold" href="#cast">Cast IFM talent</a>')}
<section class="sec--tight" style="padding-block:72px"><div class="wrap stats">
 <div class="stat"><b data-count="3000" data-suffix="+">3,000+</b><span>Models from IFM</span></div>
 <div class="stat"><b data-count="500" data-suffix="+">500+</b><span>Brand collaborations</span></div>
 <div class="stat"><b data-count="300" data-suffix="+">300+</b><span>Lead actors from IFM</span></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2 class="h2">Brands we've<br>worked with</h2><p>Fashion weeks, model hunts, award shows, production houses and press.</p></div><div class="logos">{wall}</div></div></section>
<section class="sec sec--ink" id="cast"><div class="wrap split split--top">
 <div><p class="eyebrow">For brands, agencies &amp; productions</p><h2 class="h2 mt-s">Cast IFM<br>talent</h2><p class="lead mt-s">Need actors, models or kids for a film, ad, catalogue or show? Tell us the brief and we'll share profiles.</p><ul class="ticks mt-m"><li>Actors for films, web series &amp; TV</li><li>Models for runway, print &amp; campaigns</li><li>Kids &amp; teen talent</li><li>Event and promotional talent</li></ul></div>
 <div class="panel">
  <form class="form" data-form="casting" novalidate>
   {field('name','Your name',ph='Full name',auto='name').replace('{fid}','ca')}
   {field('company','Company / production',ph='Brand, agency or production house').replace('{fid}','ca')}
   {field('phone','Phone','tel',ph='10-digit mobile',auto='tel').replace('{fid}','ca')}
   {field('email','Work email','email',ph='you@company.com',auto='email').replace('{fid}','ca')}
   <div class="field"><label for="f-project-ca">Project type <span class="req">*</span></label><select class="select" id="f-project-ca" name="project" required><option value="">Select</option><option>Feature film</option><option>Web series / OTT</option><option>TV serial</option><option>Ad film / TVC</option><option>Print / catalogue</option><option>Runway / event</option></select><span class="err"></span></div>
   {field('date','Shoot date','date',req=False).replace('{fid}','ca')}
   {field('talent','Talent needed','textarea',ph='Roles, gender, age range, languages, look, number of people',full=True).replace('{fid}','ca')}
   <div class="field full"><label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree to be contacted about this brief.</span></label><span class="err"></span></div>
   <div class="full"><button class="btn btn--gold" type="submit">Send casting brief</button></div>
  </form>
  <div class="form-success" role="status"><h3 class="h3">Brief received.</h3><p>Our casting team will reply with profiles shortly.</p><p data-wa-note hidden class="form-note">WhatsApp has opened with your brief filled in.</p></div>
 </div>
</div></section>
{spotlight('clients')}
</main>'''
    return head('Brands & Media — Clients of IFM Film Institute | Cast IFM Talent','Brands, fashion weeks and productions IFM talent has worked with. Brands and productions can send a casting brief for actors, models and kids.','clients.html','our-clients/') + header('clients.html') + body + footer()
PAGES['clients.html'] = clients

# ---------------------------------------------------------------- BLOG
POSTS = [('Best Film School in Bangalore','2026-07-20','film','Film Making','A beginner\'s guide to starting a film career and choosing the right film school in Bengaluru.','film-school-in-bangalore/'),
 ('Acting School in Bangalore','2026-07-15','acting','Acting','What professional acting training at IFM looks like, and who it\'s for.','acting-school-in-bangalore-4/'),
 ('Acting Classes Bangalore','2026-07-11','acting','Acting','Bengaluru is a growing hub for film and digital entertainment — here\'s how acting classes fit in.','acting-classes-bangalore/'),
 ('Modelling Agency in Bangalore','2026-07-11','modelling','Modelling','The modelling opportunities in Bengaluru and how an agency helps you reach them.','modelling-agency-in-bangalore-2/'),
 ('Best Film Acting Course in Bangalore','2026-06-14','acting','Acting','How to choose a film acting course — plus a short film made by IFM students.','best-film-acting-course-in-bangalore/'),
 ('#1 Top Modeling Institute in Bangalore','2026-06-11','modelling','Modelling','Why choosing the right modelling institute shapes your career.','1-top-modeling-institute-in-bangalore/'),
 ('#1 Top Modeling Agency in Bangalore','2026-06-02','modelling','Modelling','Runway, posing, grooming and portfolio training explained.','1-top-modeling-agency-in-bangalore/'),
 ('#1 Best Modeling Agency in Bangalore','2026-06-02','modelling','Modelling','Runway and pageant coaching, portfolio work and casting for male, female and kids models.','1-best-modeling-agency-in-bangalore/'),
 ('Film Institute in Bangalore','2026-05-24','acting film','Acting · Film Making','Choosing a film institute is the first step toward a career in cinema.','top-film-institute-in-bangalore-3/'),
 ('Top Acting Classes in Bangalore for Adults','2026-05-18','acting','Acting','Acting classes for adult learners in Bengaluru — it\'s never too late to start.','top-acting-classes-in-bangalore-for-adults/')]
def blog():
    import datetime
    cards = ''.join(f'<a class="post rv" data-cat="{c}" href="https://ifmfilminstitute.in/{u}"><span class="tag" style="align-self:flex-start">{cl}</span><h3>{t}</h3><p class="muted" style="font-size:14px">{e}</p><time datetime="{d}">{datetime.date.fromisoformat(d).strftime("%d %b %Y")}</time></a>' for t,d,c,cl,e,u in POSTS)
    body = f'''<main id="main">
{phero('Career<br>guides','Advice on acting, modelling and film making careers — from choosing a school to your first audition.',[('about.html','About'),'Blog'],'class-6.webp','IFM Blog')}
<section class="sec"><div class="wrap">
 <div class="chips" data-filter-group="#posts" role="group" aria-label="Filter posts"><button class="chip" data-filter="all" aria-pressed="true">All</button><button class="chip" data-filter="acting" aria-pressed="false">Acting</button><button class="chip" data-filter="modelling" aria-pressed="false">Modelling</button><button class="chip" data-filter="film" aria-pressed="false">Film making</button></div>
 <div class="grid g3" id="posts">{cards}</div>
 <p class="note mt-l">These cards link to the existing articles. 300+ posts live on the current blog (31 pages); migrate the articles into this template when the CMS is chosen.</p>
</div></section>
{spotlight('blog')}
</main>'''
    return head('Blog — Acting, Modelling & Film Making Career Guides | IFM','Career guides from IFM Film Institute on acting classes, modelling agencies and film schools in Bengaluru.','blog.html','blog-career-building-modelling-acting-ifm/') + header('blog.html') + body + footer()
PAGES['blog.html'] = blog

# ---------------------------------------------------------------- CONTACT
def contact():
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
{phero('Let\'s talk<br>about you','Call, WhatsApp or send an enquiry — our counsellors will help you pick the right course and batch.',['Contact'],'hero-stage.webp','Contact us')}
<section class="sec" id="enquire"><div class="wrap split split--top contact-split">
 <div>
  <div class="cinfo">
   <a href="tel:{TEL}"><span class="icon">{I['phone']}</span><span><small>Call us</small><strong>{PHONE}</strong><br><span class="muted" style="font-size:13px">To enrol and learn about courses</span></span></a>
   <a href="https://wa.me/{WA}" target="_blank" rel="noopener"><span class="icon">{I['wa'].replace('<svg','<svg fill="currentColor"')}</span><span><small>WhatsApp</small><strong>{PHONE}</strong><br><span class="muted" style="font-size:13px">Get a quick brief on acting, modelling &amp; direction</span></span></a>
   <a href="mailto:{EMAIL}"><span class="icon">{I['mail']}</span><span><small>Email</small><strong>{EMAIL}</strong></span></a>
   <a href="{MAPS}" target="_blank" rel="noopener"><span class="icon">{I['pin']}</span><span><small>Studio</small><strong>{ADDR}</strong></span></a>
  </div>
  <iframe class="map mt-m" loading="lazy" title="Map to IFM Film Institute" src="https://www.google.com/maps?q=12.9754,77.6030&z=16&output=embed"></iframe>
 </div>
 <div class="panel">
  <h2 class="h3">Request a call back</h2><p class="muted mt-s" style="font-size:14px">Two quick steps. We'll call with fees, batch dates and answers.</p>
  <div class="steps-ind mt-m" aria-hidden="true"><span></span><span></span></div>
  <form data-form="contact" novalidate>{step1}{step2}</form>
  <div class="form-success" role="status"><h3 class="h3">Thank you — we'll call you soon.</h3><p>Our admissions team will reach out to talk through courses, fees and the next batch.</p><p class="form-note mt-s" data-wa-note hidden>We've also opened WhatsApp with your details filled in — just press send.</p></div>
 </div>
</div></section>
</main>'''
    body = body.replace('<div class="steps-ind mt-m" aria-hidden="true"><span></span><span></span></div>\n  <form data-form="contact" novalidate>', '<form data-form="contact" novalidate><div class="steps-ind mt-m" aria-hidden="true"><span></span><span></span></div>')
    return head('Contact IFM Film Institute — Brigade Road, Bengaluru','Contact IFM Film Institute: call or WhatsApp +91 96114 34987, email ifmfilminstitute@gmail.com, or visit #35, Church Street, Brigade Road, Bengaluru 560001.','contact.html','film-institute-in-bangalore-contact-us/') + header('contact.html', solid=False) + body + footer()
PAGES['contact.html'] = contact

# ---------------------------------------------------------------- LEGAL + 404
def legal(fn, title, sections, canon):
    s = ''.join(f'<h2 class="h3 mt-l gold">{h}</h2><p class="mt-s">{p}</p>' for h,p in sections)
    body = f'''<main id="main">{phero(title,'Last updated: [add date before launch]',[title],'stage-bg.webp')}<section class="sec"><div class="wrap prose" style="color:#cfcfcf"><p class="note">Draft for review by IFM\'s legal adviser before publishing.</p>{s}<p class="mt-l">Questions: <a class="gold" href="mailto:{EMAIL}">{EMAIL}</a> · {PHONE}</p></div></section></main>'''
    return head(f'{title} | IFM Film Institute', f'{title} for IFM Film Institute, Bengaluru.', fn, canon) + header(fn, solid=True) + body + footer()
PAGES['privacy-policy.html'] = lambda: legal('privacy-policy.html','Privacy Policy',[
 ('What we collect','When you submit an enquiry, casting brief or newsletter sign-up we collect the details you enter — such as your name, phone number, email, course of interest and, for kids\' courses, a parent or guardian\'s name and the child\'s age.'),
 ('How we use it','To respond to your enquiry, share course, batch and fee information, and — if you opt in — send updates about batches, auditions and shows. We do not sell your data.'),
 ('WhatsApp and third parties','If you choose to continue on WhatsApp, your message is handled under WhatsApp\'s own terms. Embedded YouTube videos and Google Maps load only when used and are subject to those providers\' policies.'),
 ('Children','Enquiries for kids\' and teen courses must be made by a parent or guardian.'),
 ('Your choices','You can ask us to update or delete your details, or unsubscribe from updates, at any time by emailing us.')],'privacy-policy/')
PAGES['terms.html'] = lambda: legal('terms.html','Terms & Conditions',[
 ('Courses','Course content, duration, batch timings and fees are confirmed in writing at enrolment and may be updated between batches.'),
 ('Fees and refunds','[Add IFM\'s fee payment, instalment and refund policy here.]'),
 ('Shoots, shows and media','Students may be photographed or filmed during classes, productions and shows. IFM may use this material to promote the institute. Tell us in writing if you wish to opt out.'),
 ('Placements','IFM provides audition and placement support; specific roles or work are not guaranteed.'),
 ('Conduct','Students are expected to behave professionally on campus, on set and at events.')],'')
def notfound():
    body = f'''<main id="main"><section class="hero" style="min-height:80svh"><div class="hero__bg"><img src="assets/img/stage-bg.webp" alt=""></div><div class="wrap"><span class="hero__script">Cut!</span><h1 class="display h1">Scene<br>not found</h1><p>The page you were looking for has moved or no longer exists.</p><div class="hero__actions"><a class="btn btn--white" href="index.html">Back to home</a><a class="btn btn--ghost" href="courses.html">See courses</a></div></div></section></main>'''
    return head('Page not found | IFM Film Institute','Page not found.','404.html','') + header('', solid=True) + body + footer()
PAGES['404.html'] = notfound
