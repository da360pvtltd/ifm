from partials import *

PAGES = {}

# ---------------------------------------------------------------- HOME (Figma-exact)
def fcard(img, alt, play='e552b', vid='TODO', pos='50% 16%'):
    src = videos.thumb(vid) if img is None else img if img.startswith('assets/') else f'assets/fig/{img}.webp'
    lb = ' fcard--16x9' if img is None and not videos.BY_ID[vid]['portrait'] else ''
    return f'<figure class="fcard{lb}"><img class="ph" src="{src}" alt="{alt}" loading="lazy" draggable="false" style="object-position:{pos}"><button type="button" class="fplay" data-video="{vid}"{short_attr(vid)} aria-label="Play video: {alt}"><img src="assets/fig/{play}.svg" alt=""></button></figure>'

def fcar_nav(label):
    return f'<div class="fcar__nav"><button type="button" class="fcar__btn" data-fprev aria-label="Previous {label}">{I["left"]}</button><div class="fbar" aria-hidden="true"><i></i></div><button type="button" class="fcar__btn" data-fnext aria-label="Next {label}">{I["right"]}</button></div>'

def home():
    tiles = ''.join(f'<a class="h-tile" href="{h}"><img src="assets/fig/{i}.webp" alt="" style="object-position:{p}"><span class="h-tile__name">{t}</span><span class="h-tile__btn">KNOW MORE</span></a>' for h,i,t,p in [
        ('acting-classes-bangalore.html','tile-acting','ACTING','50% 20%'),
        ('modeling-courses-bangalore.html','tile-modeling','MODELING','50% 16%'),
        ('film-direction-course-bangalore.html','tile-direction','DIRECTION','50% 24%'),
        ('film-academy-bangalore.html','tile-filmmaking','FILM MAKING','50% 22%')])
    mq = [
        ('assets/fig/mq-icw.webp','India Couture Week'),
        ('assets/fig/mq-bigbang.webp','Big Bang 2019'),
        ('assets/fig/mq-fdci.webp','FDCI'),
        ('assets/fig/mq-hombale.webp','Hombale Films'),
        ('assets/fig/mq-blenders.webp','Blenders Pride Fashion Tour'),
        ('assets/fig/mq-orion.webp','Orion Model Hunt 2026'),
        ('assets/fig/mq-lakme.webp','Lakm\u00e9 Fashion Week'),
        ('assets/logos/l-toi.webp','The Times of India')]
    seq = [mq[-1]] + mq*3
    mq_html = ''.join(f'<img src="{src}" alt="{alt if 1 <= k <= len(mq) else ""}"{"" if 1 <= k <= len(mq) else " aria-hidden=\"true\""} loading="lazy">' for k,(src,alt) in enumerate(seq))
    cls_items = [
        ('cr-1','On set: clapboard','50% 25%','0EsGZ_JVpUU'),
        ('cr-2','Camera handling','50% 20%','Ys48-O2Wo1I'),
        ('cr-3','Runway walk','50% 14%','uSpE0Gh2gJA'),
        ('assets/img/class-7.webp','Ramp rehearsal','50% 14%','qQYFiL_L2KM'),
        ('tile-acting','Scene rehearsal','50% 20%','7VYEHO-ifow'),
        ('tile-modeling','Stage presence','50% 16%','fRho9fcXyOA'),
    ]
    classroom = ''.join(fcard(im, cap, vid=v, pos=pos) for im, cap, pos, v in cls_items)
    prod = ''.join(fcard(f'pr-{n}', c, vid=v, pos='50% 25%') for n,c,v in [(1,'Kedi Nan Maklu, IFM student short film','hVFxa3XZjjk'),(0,'Panache Summer Runway 2022','tweUdn1CY34'),(2,'Panache Fashion Week runway','3UYTVfc6vTk')])
    testi = ''.join(fcard(im and f'assets/img/{im}', f'Student story: {cap}', play='3634c', vid=v, pos='50% 14%') for im, cap, v in STORIES)
    feats = [('users','Learn From<br>Industry Professionals','Gain practical skills and industry insights from experienced mentors who bring real-world expertise to every session.'),
             ('clap','Real Production<br>Experience','Get hands-on experience working on short films, in-house productions, and creative filmmaking projects.'),
             ('star','Auditions &amp; Industry<br>Exposure','Explore opportunities in films, television, advertisements, and fashion while building valuable industry connections.'),
             ('camera','Build Your Professional Portfolio','Create an impressive portfolio through practical assignments, photoshoots, and projects that showcase your talent.')]
    feat_html = ''.join(f'<div class="h-feat f{i}"><span class="h-feat__icon" aria-hidden="true">{I[ic]}</span><h3>{t}</h3><p>{d}</p></div>' for i,(ic,t,d) in enumerate(feats,1))
    stars = [('s1','assets/fig/star-chinmayee.webp','Chinmayee','IFM alumna · Model &amp; actor','50% 14%'),
             ('s2','assets/alumina/ashika_.s._shetty.png','Ashika Shetty','IFM alumna · Actor','50% 50%'),
             ('s3','assets/alumina/divyasuresh.official.png','Divya Suresh Rao','IFM alumna · Actor','58% 12%'),
             ('s4','assets/alumina/lakshit.png','Lakshit','IFM alumnus','50% 50%')]
    star_html = ''.join(f'<article class="h-star {k}"><div class="h-star__img"><img src="{im}" alt="{n}" loading="lazy" style="object-position:{p}"></div><h3>{n}</h3><p>{d}</p><a class="h-ig" href="{IG_MAIN}" target="_blank" rel="noopener" aria-label="{n} on Instagram"><img src="assets/fig/ig.png" alt=""></a></article>' for k,im,n,d,p in stars)
    mentors = [('m1','assets/fig/mentor-jn-ravi.webp','JN Ravi','Founder','50% 15%'),('m2','assets/fig/mentor-madhusudhan.webp','Madhusudhan KJ','Film student\u2019s specialist and film education expert','50% 15%'),('m3','assets/fig/mentor-ananth-raju.webp','R Ananth Raju','Film Direction','50% 10%'),('m4','assets/alumina/Bengaluru-Srinidhi.jpg','Srinidhi Bengaluru','Mentor','50% 15%')]
    mentor_html = ''.join(f'<article class="h-mentor {k}"><div class="h-mentor__img"><img src="{im}" alt="{n}" loading="lazy" style="object-position:{p}"></div><h3>{n}</h3><p>{r}</p></article>' for k,im,n,r,p in mentors)
    gal = [('ga wide','g-award','IFM award night','50% 18%'),('gb tall','g-lineup','Modelling batch line-up','50% 14%'),('gc','g-redgown','Portfolio shoot','50% 14%'),('gd','g-ipl','IFM models at a brand event','50% 14%'),('ge','g-panache','Panache runway','50% 16%'),('gf','g-black','Portfolio shoot','50% 8%'),('gg wide','g-runway','Panache grand finale','50% 22%')]
    gal_html = ''.join(f'<a class="{c}" href="assets/fig/{i}.webp" data-lightbox="home"><img src="assets/fig/{i}.webp" alt="{a}" loading="lazy" style="object-position:{p}"></a>' for c,i,a,p in gal)
    media = ''.join(f'<img class="{c}" src="assets/fig/{i}.png" alt="{a}" loading="lazy">' for c,i,a in [('mt','m-tnit','TNIT Awards'),('mb','m-blr','BLR Model Hunt 2026'),('mo','m-toi','The Times of India')])
    opts = ''.join(f'<option value="{v}">{l}</option>' for v,l in COURSES)
    fq = seo_faqs('index.html')
    body = f'''<main id="main" class="fx">
<section class="h-hero" aria-label="Introduction">
 <img class="h-hero__bg" src="assets/fig/hero.webp" alt="" fetchpriority="high">
 <div class="h-hero__video" data-hero-yt="4sEHGAPXHzI" data-hero-start="14" aria-hidden="true"></div>
 <h1 class="h-hero__title"><span class="h-script">Build Your Career in</span> <span class="h-line h-line--1">Acting,</span> <span class="h-line h-line--2">Modeling</span><span class="h-amp" aria-hidden="true">&amp;</span><span class="sr-only"> and </span> <span class="h-line h-line--3">Film Making</span></h1>
 <p class="h-hero__lead">Your premier destination for developing your acting, modelling and film direction skills. Getting started on your journey towards success in the entertainment industry is easy and can be done today!</p>
 <a class="fbtn fbtn--white h-hero__cta" href="#enquire">Enquire now</a>
 <button type="button" class="h-hero__ctrl" data-hero-toggle aria-label="Pause background video" aria-pressed="false" hidden><svg class="ic-pause" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><rect x="3" y="2.5" width="3.5" height="11" rx="0.8"/><rect x="9.5" y="2.5" width="3.5" height="11" rx="0.8"/></svg><svg class="ic-play" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M4 2.5l9.5 5.5L4 13.5z"/></svg></button>
</section>

<section class="h-tiles" aria-label="Courses"><div class="h-tiles__row">{tiles}</div></section>

<section class="h-intro" aria-label="About IFM">
 <p class="h-intro__p">For 30+ years, IFM Film Institute has helped aspiring actors, models and filmmakers build confidence and enter the industry through practical training, experienced mentorship and creative exposure. Established in Bengaluru in 1995.</p>
 <a class="h-intro__link" href="acting-academy-bangalore.html">Discover IFM →</a>
 <div class="h-mq" role="region" aria-label="Brands and platforms our talent has worked with"><div class="h-mq__track">{mq_html}</div></div>
</section>

<section class="h-class" aria-labelledby="h-class-t">
 <h2 class="fh-sec h-class__h" id="h-class-t">From classrooms to<br>camera rolls</h2>
 <p class="h-class__d">Experience the creative process through practical sessions, on-camera training, filmmaking exercises and collaborative productions.</p>
 <div class="fcar" data-start="0"><div class="fcar__track" tabindex="0" aria-label="Classroom videos">{classroom}</div></div>
 {fcar_nav('classroom video')}
 <a class="fbtn fbtn--line h-class__btn" href="life-at-ifm.html">Explore Life @IFM</a>
</section>

<section class="h-prod" id="productions" aria-labelledby="h-prod-t">
 <h2 class="fh-sec h-prod__h" id="h-prod-t">Stories created.<br>Talent discovered.</h2>
 <div class="fcar" data-start="0"><div class="fcar__track" tabindex="0" aria-label="Productions">{prod}</div></div>
 {fcar_nav('production')}
 <a class="fbtn fbtn--line h-prod__btn" href="life-at-ifm.html#productions">View all productions</a>
</section>

<section class="h-stats" aria-label="IFM in numbers">
 <div class="h-stat t1"><b data-count="3000" data-suffix="+">3,000+</b><span>Models From IFM</span></div>
 <div class="h-stat t2"><b data-count="500" data-suffix="+">500+</b><span>Brand Collaborations</span></div>
 <div class="h-stat t3"><b data-count="300" data-suffix="+">300+</b><span>Lead Actors From IFM</span></div>
</section>

<section class="h-gold" aria-label="Opportunities, stars and mentors">
 <h2 class="fh-big h-gold__h1">More than training.<br>A world of opportunities.</h2>
 <div class="h-feats">{feat_html}</div>
 <a class="fbtn fbtn--black h-gold__enq" href="#enquire">Enquire now</a>
 <span class="h-gold__rule" aria-hidden="true"></span>
 <h2 class="fh-display h-stars-h">Our Alumni &amp; Stars</h2>
 <p class="h-stars-p">Meet the talented individuals who began their creative journey at IFM and discover where their passion has taken them.</p>
 <div class="h-stars">{star_html}</div>
 <h2 class="fh-big h-mentors-h">Meet your<br>mentors</h2>
 <p class="h-mentors-p">Learn from those who know the industry</p>
 <div class="h-mentors">{mentor_html}</div>
</section>

<section class="h-gal" aria-labelledby="h-gal-t">
 <h2 class="fh-sec" id="h-gal-t">Moments that tell<br>our story.</h2>
 <div class="h-gal__grid">{gal_html}</div>
 <a class="fbtn fbtn--line fbtn--plain h-gal__btn" href="gallery.html">Explore Our Gallery</a>
</section>

<section class="h-testi" id="testimonials" aria-labelledby="h-testi-t">
 <h2 class="fh-sec" id="h-testi-t">Real experiences<br>real stories</h2>
 <div class="fcar" data-start="0"><div class="fcar__track" tabindex="0" aria-label="Student video testimonials">{testi}</div></div>
 {fcar_nav('testimonial')}
 <a class="fbtn fbtn--line h-testi__btn" href="our-stars.html">View all</a>
</section>

<section class="h-media" aria-labelledby="h-media-t">
 <h2 class="fh-sec" id="h-media-t">Media &amp; awards</h2>
 <div class="h-media__row">{media}</div>
</section>

<section class="sec sec--ink" id="faqs" aria-labelledby="h-faq-t"><div class="wrap split split--top">
 <div><h2 class="h2" id="h-faq-t">Acting, film &amp;<br>modeling FAQs</h2>
  <div class="prose muted mt-m"><p>Our drama classes in Bangalore mix scene work, voice training and camera practice, so every session feels like an acting workshop in Bangalore rather than a lecture. You can also join <a class="gold" href="film-academy-bangalore.html">film courses in Bangalore</a>, learn <a class="gold" href="film-direction-course-bangalore.html">film direction</a> or train as a <a class="gold" href="modeling-courses-bangalore.html">model</a>.</p>
  <p class="mt-s">Comparing the top acting schools in Bangalore? See what our <a class="gold" href="acting-classes-bangalore.html">film acting classes in Bangalore</a> cover, or read more about <a class="gold" href="acting-academy-bangalore.html">our acting academy</a>.</p></div></div>
 {faq(fq)}
</div></section>

{fspot('home')}
</main>'''
    return head('index.html',faqs=fq) + header('index.html') + body + footer()
PAGES['index.html'] = home

# ---------------------------------------------------------------- COURSES OVERVIEW
COURSE_CARDS = [
 ('acting','acting-classes-bangalore.html','assets/img/course-acting.webp','50% 35%','Film Acting Course','Dialogue, expression, improvisation and on-camera performance — with a short film to act in or direct.','4 or 6 months','Acting'),
 ('acting','acting-classes-bangalore.html#screen','assets/img/testi-3.webp','50% 12%','Screen Acting Course','Camera-first acting for films, web series, TV and ads: framing, continuity, eye-lines and auditions.','4 or 6 months','Acting'),
 ('film','film-academy-bangalore.html','assets/img/course-filmmaking.webp','50% 28%','Film Making Course','Script to screen: writing, cinematography, editing and sound — you make short films from pre- to post-production.','4 or 6 months','Film'),
 ('film','film-direction-course-bangalore.html','assets/img/course-direction.webp','50% 42%','Film Direction Course','Lead the set: shot design, working with actors, and directing IFM-produced short films with industry crews.','4 or 6 months','Film'),
 ('modelling','modeling-courses-bangalore.html#female','assets/img/course-modelling.webp','50% 18%','Female Modelling','Ramp walk, posing, grooming and pageant coaching, a portfolio shoot and a grand-finale runway.','4 or 6 months','Modelling'),
 ('modelling','modeling-courses-bangalore.html#male','assets/fig/star-ajay.webp','50% 10%','Male Modelling','Runway, commercial and fashion modelling with grooming, fitness awareness, portfolio and casting prep.','4 or 6 months','Modelling'),
 ('modelling kids','modeling-courses-bangalore.html#kids','assets/fig/g-lineup.webp','50% 14%','Kids & Teen Modelling','Confidence-first training for ages 4+ and teens: walk, pose, expression, portfolio and a stage debut.','4 or 6 months','Modelling'),
 ('film workshop','film-making-workshop.html','assets/fig/hero.webp','62% 28%','Film Making Workshop','A short, hands-on intensive to make your first film. Ideal for beginners testing the waters.','Short format','Workshop'),
]
def course_cards():
    return ''.join(f'''<article class="ccard rv" data-cat="{cat}"><a class="ccard__img" href="{h}"><img src="{img}" alt="" loading="lazy" style="object-position:{pos}"></a><div class="ccard__body"><div class="ccard__meta">{tag} · {dur} · In person</div><h3 class="h3"><a href="{h}">{t}</a></h3><p>{d}</p><div class="ccard__foot"><a class="link-arrow" href="{h}">Course details</a><a class="btn btn--cta btn--sm" href="contact.html?course={'film-acting' if 'Film Acting' in t else 'screen-acting' if 'Screen' in t else 'film-making' if t=='Film Making Course' else 'film-direction' if 'Direction' in t else 'female-modelling' if 'Female' in t else 'male-modelling' if t=='Male Modelling' else 'kids-teen-modelling' if 'Kids' in t else 'workshop'}#enquire">Enquire</a></div></div></article>''' for cat,h,img,pos,t,d,dur,tag in COURSE_CARDS)

def courses():
    fq = [('Do I need prior experience to join?','No. Our regular and weekend courses start from the fundamentals. Students with experience are placed in the same practical sessions and progress faster through scene, camera and production work.'),
          ('What is the difference between the regular and weekend batch?','Both cover the same programme. The <strong>regular batch runs for 4 months</strong> with weekday classes; the <strong>weekend batch runs for 6 months</strong> for students and working professionals who can only attend on Saturdays and Sundays.'),
          ('Are classes online or offline?','All courses are taught in person at our studio on Church Street, Bengaluru.'),
          ('What are the fees?','Fees depend on the course and batch you choose. Our counsellor shares the current fee structure, instalment options and next batch dates on a free counselling call — <a class="gold" href="contact.html#enquire">request one here</a>.'),
          ('Will I get auditions or placements?','Yes. After your course, IFM supports students with auditions and placement opportunities for films, TV serials, ad shoots and runway shows.'),
          ('Is there an age limit?','Kids modelling starts from age 4, with a separate teen track. Acting, film making and direction courses are open to adults of all ages.')]
    quiz = '''<div class="quiz rv">
 <p class="quiz__prog">Question 1 of 3</p>
 <div class="quiz__q"><h3 class="h3">Where do you see yourself?</h3><div class="quiz__opts">
  <button data-score="acting">In front of the camera, playing characters</button><button data-score="modelling">On the runway or in a brand campaign</button><button data-score="film">Behind the camera, telling the story</button><button data-score="kids">I'm a parent looking for my child</button></div></div>
 <div class="quiz__q" hidden><h3 class="h3">Which part sounds most exciting?</h3><div class="quiz__opts">
  <button data-score="acting">Learning a scene and performing it</button><button data-score="modelling">A portfolio shoot and a grand finale</button><button data-score="film">Writing, shooting and editing a short film</button><button data-score="kids">Building confidence on stage</button></div></div>
 <div class="quiz__q" hidden><h3 class="h3">How much time can you give?</h3><div class="quiz__opts">
  <button data-score="acting,modelling,film">Weekdays — I want the 4-month regular batch</button><button data-score="acting,modelling,film">Weekends only — 6-month batch</button><button data-score="film">Just a few days to try it out</button></div></div>
 <div class="quiz__result" hidden>
  <div data-result="acting" hidden><h3 class="h2 gold">Film Acting</h3><p class="mt-s muted">Scene work, camera acting and a short film released on YouTube.</p><div class="flex mt-m"><a class="btn btn--cta" href="contact.html?course=film-acting#enquire">Enquire about acting</a><a class="btn btn--ghost" href="acting-classes-bangalore.html">See the course</a></div></div>
  <div data-result="modelling" hidden><h3 class="h2 gold">Modelling</h3><p class="mt-s muted">Ramp, posing, grooming, portfolio and a grand finale at a 5-star hotel.</p><div class="flex mt-m"><a class="btn btn--cta" href="contact.html?course=female-modelling#enquire">Enquire about modelling</a><a class="btn btn--ghost" href="modeling-courses-bangalore.html">See the course</a></div></div>
  <div data-result="film" hidden><h3 class="h2 gold">Film Making &amp; Direction</h3><p class="mt-s muted">Short films from script to screen, with guest masterclasses.</p><div class="flex mt-m"><a class="btn btn--cta" href="contact.html?course=film-making#enquire">Enquire about film making</a><a class="btn btn--ghost" href="film-academy-bangalore.html">See the course</a></div></div>
  <div data-result="kids" hidden><h3 class="h2 gold">Kids &amp; Teen Modelling</h3><p class="mt-s muted">From age 4: walk, pose, expression and a first stage show.</p><div class="flex mt-m"><a class="btn btn--cta" href="contact.html?course=kids-teen-modelling#enquire">Enquire for my child</a><a class="btn btn--ghost" href="modeling-courses-bangalore.html#kids">See the course</a></div></div>
  <button class="link-arrow mt-m" data-restart style="background:none;border:0;border-bottom:1px solid;color:#aaa;cursor:pointer">Start again</button>
 </div>
</div>'''
    tbl = '''<div class="tbl-wrap rv"><table class="tbl"><thead><tr><th scope="col">Course</th><th scope="col">Best for</th><th scope="col">Duration</th><th scope="col">You'll make</th><th scope="col">After the course</th></tr></thead><tbody>
<tr><th scope="row">Film / Screen Acting</th><td>Aspiring actors for film, TV, web &amp; ads</td><td>4 mo regular · 6 mo weekend</td><td>A short film (act or direct)</td><td>Auditions &amp; placements</td></tr>
<tr><th scope="row">Film Making</th><td>Storytellers who want to shoot &amp; edit</td><td>4 mo regular · 6 mo weekend</td><td>Short films, pre- to post-production</td><td>Internships &amp; crew work</td></tr>
<tr><th scope="row">Film Direction</th><td>Future directors</td><td>4 mo regular · 6 mo weekend</td><td>Direct an IFM-produced short</td><td>Portfolio + industry contacts</td></tr>
<tr><th scope="row">Female / Male Modelling</th><td>Runway, commercial &amp; pageant</td><td>4 mo regular · 6 mo weekend</td><td>Portfolio + grand-finale runway</td><td>Casting &amp; show calls</td></tr>
<tr><th scope="row">Kids &amp; Teen Modelling</th><td>Ages 4+ and teens</td><td>4 mo regular · 6 mo weekend</td><td>Portfolio + stage debut</td><td>Kids' shoots &amp; shows</td></tr>
</tbody></table></div>'''
    body = f'''<main id="main">
{phero('Our<br>Courses','Six in-person programmes in acting, modelling and film making — each with regular (4-month) and weekend (6-month) batches, taught by working industry mentors.',['Courses'],'course-acting.webp','Admissions open',f'<a class="btn btn--cta" href="#finder">Find my course</a><a class="btn btn--ghost" href="#compare">Compare courses</a>',pos='50% 35%')}
<section class="sec">
 <div class="wrap">
  <div class="chips" data-filter-group="#course-grid" role="group" aria-label="Filter courses">
   <button class="chip" data-filter="all" aria-pressed="true">All</button><button class="chip" data-filter="acting" aria-pressed="false">Acting</button><button class="chip" data-filter="modelling" aria-pressed="false">Modelling</button><button class="chip" data-filter="film" aria-pressed="false">Film making &amp; direction</button><button class="chip" data-filter="kids" aria-pressed="false">Kids &amp; teens</button>
  </div>
  <div class="grid g3" id="course-grid">{course_cards()}</div>
 </div>
</section>
<section class="sec sec--ink" id="finder">
 <div class="wrap split split--top">
  <div><h2 class="h2">Not sure where<br>to start?</h2><p class="lead mt-s">Answer three quick questions and we'll point you to the programme that fits — then talk it through on a free counselling call.</p></div>
  {quiz}
 </div>
</section>
<section class="sec" id="compare">
 <div class="wrap"><div class="sec-head"><h2 class="h2">Compare<br>at a glance</h2><p>Every course is in person, mentor-led and ends with work you can show — a film, a portfolio or a runway.</p></div>{tbl}</div>
</section>
<section class="sec sec--gold">
 <div class="wrap split">
  <div><h2 class="h2">Regular or<br>weekend?</h2><p class="lead mt-s">Same programme, same mentors, same showcase. Pick the pace that fits your life.</p></div>
  <div class="grid g2">
   <div class="card"><span class="display" style="font-size:40px">4</span><h3 class="h3">Months · Regular batch</h3><p>Weekday classes for students and full-time aspirants who want to move fast.</p></div>
   <div class="card"><span class="display" style="font-size:40px">6</span><h3 class="h3">Months · Weekend batch</h3><p>Saturday–Sunday classes for college students and working professionals.</p></div>
  </div>
 </div>
</section>
<section class="sec"><div class="wrap split split--top"><div><h2 class="h2">Frequently<br>asked</h2><p class="muted mt-s">Can't find your answer? <a class="gold" href="https://wa.me/{WA}">WhatsApp us</a>.</p></div>{faq(fq)}</div></section>
{spotlight('courses')}
</main>'''
    return head('courses.html','Acting, Modelling & Film Making Courses in Bengaluru | IFM','Compare IFM\'s acting, modelling, film making and direction courses: 4-month regular and 6-month weekend batches, in person in Bengaluru.',faqs=fq) + header('courses.html') + body + footer()
PAGES['courses.html'] = courses

# ---------------------------------------------------------------- ACTING
def acting():
    mods = [('Voice &amp; dialogue','<ul><li>Dialogue delivery and voice modulation</li><li>Diction, pace and pauses for screen</li></ul>'),
            ('Face, body &amp; expression','<ul><li>Facial expressions and body language</li><li>Emotional range and recall</li><li>Movement and physical presence</li></ul>'),
            ('Character &amp; improvisation','<ul><li>Character analysis and back-story</li><li>Improvisation and theatre games</li><li>Scene study and scene performances</li></ul>'),
            ('Camera acting','<ul><li>Camera awareness and screen performance</li><li>Shot sizes, eye-lines and continuity</li><li>Camera-facing sessions and playback reviews</li></ul>'),
            ('Audition craft','<ul><li>Audition preparation and mock auditions</li><li>Self-tapes and introductions</li><li>Handling casting directors and callbacks</li></ul>'),
            ('Production &amp; showcase','<ul><li>Act in — or direct — a short film produced by IFM</li><li>Work with real crews on set</li><li>Films released on IFM\'s YouTube channel</li></ul>')]
    fq = [('Which acting course should I choose — Film Acting or Screen Acting?','Film Acting builds the complete actor: voice, body, character and performance. Screen Acting focuses on acting for the camera — framing, continuity and auditions for films, web series, TV and ads. Our counsellor can help you choose.'),
          ('How long is the acting course?','The regular batch is 4 months and the weekend batch is 6 months. Both are taught in person at our Church Street studio.'),
          ('Will I act in a real film?','Yes. During the course students act in short films produced by IFM — or direct one — and these are released on YouTube.'),
          ]
    fq = seo_faqs('acting-classes-bangalore.html') + fq
    journey = ''.join(f'<li><h4>{t}</h4><p>{d}</p></li>' for t,d in [('Enquire','Tell us your goals — call, WhatsApp or the form.'),('Counselling','A free call to pick the right course and batch.'),('Train','Voice, expression, character and camera work.'),('Shoot','Act in or direct an IFM short film.'),('Audition','Placement support for film, TV, ads and shows.')])
    body = f'''<main id="main">
{phero('Acting Classes<br>in Bangalore','Film and screen acting, taught in person. Train the way working actors do — on the floor and in front of the camera — then act in a short film released on YouTube.',[('courses.html','Courses'),'Acting'],'course-acting.webp','Acting courses',f'<a class="btn btn--cta" href="#enquire-side">Enquire now</a><a class="btn btn--ghost" href="#curriculum">View curriculum</a>',
 '<dl class="facts"><div><dt>Duration</dt><dd>4 mo · 6 mo</dd></div><div><dt>Batches</dt><dd>Regular · Weekend</dd></div><div><dt>Mode</dt><dd>In person</dd></div><div><dt>Showcase</dt><dd>Short film on YouTube</dd></div><div><dt>After</dt><dd>Auditions &amp; placements</dd></div></dl>',pos='50% 35%')}
<section class="sec">
 <div class="wrap split split--top">
  <div>
   <h2 class="h2">Learn it.<br>Perform it.<br>Ship it.</h2>
   <div class="prose mt-m muted"><p>IFM's acting courses are built around doing. Every week mixes workshops, live performances, practical assignments and camera-facing sessions, so by the end you have not just technique but footage. Our acting training in Bangalore suits beginners and people with stage experience.</p><p>Students act in short films produced by IFM — or step behind the camera to direct one — and the finished films are released on YouTube. After the course, our team supports you with auditions and placements across films, TV serials, ad shoots and runway shows.</p></div>
   <div class="prose muted mt-s"><p>If you are comparing the best acting classes in Bangalore, or the best acting schools in Bangalore, look at how much camera time you get and what you can show at the end. At this acting institute in Bangalore, that is a finished short film.</p></div>
   <h3 class="h3 mt-l" id="screen">Two acting courses in Bangalore</h3>
   <div class="grid g2 mt-s">
    <div class="card"><h3 class="h3 gold">Film Acting</h3><p>The complete actor: voice, body, character, scene work and performance for cinema.</p></div>
    <div class="card"><h3 class="h3 gold">Screen Acting</h3><p>Camera-first craft for films, web series, TV and ads — framing, continuity and auditions.</p></div>
   </div>
   <h2 class="h2 mt-l" id="curriculum">Acting curriculum</h2>
   <div class="mt-m">{faq(mods, numbered=True)}</div>
   <h3 class="h3 mt-l">How you'll train</h3>
   <ul class="ticks ticks--2 mt-s"><li>Workshops</li><li>Live performances</li><li>Practical assignments</li><li>Mock auditions</li><li>Scene performances</li><li>Camera-facing sessions</li></ul>
  </div>
  <aside class="panel panel--sticky" id="enquire-side">{enquiry_form('acting','film-acting','Get the brochure &amp; fees',compact=False,submit='Send me details')}</aside>
 </div>
</section>
<section class="sec sec--ink"><div class="wrap"><div class="sec-head"><h2 class="h2">Your acting<br>journey</h2><p>From the first call to your first audition.</p></div><ol class="journey">{journey}</ol></div></section>
<section class="sec">
 <div class="wrap sec-head"><h2 class="h2">On set with<br>IFM students</h2><p>Short films made by IFM students — watch the kind of work you'll make.</p></div>
 <div class="wrap grid g2">{yt('hVFxa3XZjjk','Kedi Nan Maklu, IFM student short film')}{yt('RG0Ofwk9qgY','Manu, IFM student short film')}</div>
</section>
{vidrow('Inside our<br>acting classes','Clips from real sessions at IFM.',[('QPGF6gRd66w','Navarasa practice'),('NdfZAhUWm7E','Expression and movement'),('hbwKVTZIOlU','Camera acting'),('MQMai2xoT-Y','Acting guru Sadashiva Rai'),('0EsGZ_JVpUU','On set with a clapboard'),('7VYEHO-ifow','Hindi skits'),('-YWgyDY6RdQ','Green screen acting'),('r0Bg8MpSIsY','Acting workshop'),('ebd2HQcflf4','Acting for kids')],'sec--ink')}
<section class="sec sec--gold"><div class="wrap"><div class="sec-head"><h2 class="h2">Learn from<br>your mentors</h2><p>Industry professionals who teach from the set, not the textbook.</p></div>{mentors_grid()}</div></section>
<section class="sec"><div class="wrap split split--top"><h2 class="h2">Acting<br>FAQs</h2>{faq(fq)}</div></section>
{spotlight('acting-b')}
</main>'''
    return head('acting-classes-bangalore.html',faqs=fq) + header('acting-classes-bangalore.html') + body + footer()
PAGES['acting-classes-bangalore.html'] = acting

# ---------------------------------------------------------------- MODELLING
def modelling():
    topics = ['Runway &amp; ramp walk — head-ramp and mid-ramp turns','Stage presence and camera awareness','Fashion modeling','Commercial modeling — ads, catalogues, brand campaigns','Pageant modeling &amp; beauty pageant coaching','Posing, expressions and body language','Grooming — etiquette, styling, fitness awareness','Personality development','Portfolio development sessions','Casting preparation and auditions','Professional conduct on set','Live fashion events']
    finale = [('01','Portfolio photoshoot included in the course'),('02','Grand finale at a 5-star luxury hotel'),('03','Professional make-up &amp; hairstyling for the show'),('04','Designer costumes for the show'),('05','Print &amp; electronic media coverage'),('06','Event stills and video footage'),('07','Dinner party for all models after the show'),('08','Crowning ceremony — crown or tiara, sash, suit brooch &amp; trophy')]
    fin = ''.join(f'<div><b>{n}</b><p>{t}</p></div>' for n,t in finale)
    def panel(pid, title, img, lead, bullets, course, pos='50% 14%'):
        b = ''.join(f'<li>{x}</li>' for x in bullets)
        src = img if img.startswith('assets/') else f'assets/img/{img}'
        return f'''<div role="tabpanel" id="p-{pid}" aria-labelledby="tab-{pid}" {'hidden' if pid!='female' else ''}><div class="split"><img class="ratio-45" src="{src}" alt="{title}" loading="lazy" style="object-position:{pos}"><div><h3 class="h2">{title}</h3><p class="lead mt-s">{lead}</p><ul class="ticks mt-m">{b}</ul><div class="flex mt-m"><a class="btn btn--cta" href="contact.html?course={course}#enquire">Enquire for {title.split(' ')[0].lower()}</a><span class="muted" style="font-size:13px">Regular 4 months · Weekend 6 months · In person</span></div></div></div></div>'''
    tabs = f'''<div class="tabs"><div role="tablist" aria-label="Modeling programmes">
<button type="button" role="tab" id="tab-female" aria-controls="p-female" aria-selected="true">Female</button>
<button type="button" role="tab" id="tab-male" aria-controls="p-male" aria-selected="false" tabindex="-1">Male</button>
<button type="button" role="tab" id="tab-kids" aria-controls="p-kids" aria-selected="false" tabindex="-1">Kids &amp; Teen</button></div>
{panel('female','Female Modeling','gal-red-gown.webp','Runway, fashion, commercial and pageant training that ends on a real stage.',['Ramp walk, turns and stage presence','Pageant and beauty pageant coaching','Posing and expression for print and camera','Grooming, styling and etiquette','Portfolio shoot and grand-finale crowning'],'female-modelling','50% 10%')}
{panel('male','Male Modeling','assets/fig/star-ajay.webp','Build the walk, the look and the on-set professionalism brands look for.',['Runway walk and turns','Commercial and fashion posing','Grooming, fitness awareness and styling','Portfolio shoot and casting preparation','Grand-finale runway with trophy and sash'],'male-modelling','50% 12%')}
{panel('kids','Kids &amp; Teen Modeling','assets/fig/g-lineup.webp','Confidence-first training for children above 4 years and a separate teen track.',['Walk, pose and expression through play','Stage confidence and personality development','Kid-friendly portfolio shoot','Grand-finale stage debut','Parents kept in the loop at every step'],'kids-teen-modelling','50% 14%')}
</div>'''
    fq = [('What age can my child start?','Kids modeling is for children above 4 years, with a separate teen track.'),
          ('Is the portfolio shoot included?','Yes. A portfolio/photoshoot is included in every modeling course.'),
          ('What happens at the grand finale?','The course ends with a grand-finale show at a 5-star luxury hotel with make-up, hair and designer costumes provided, media coverage, a dinner party, and a crowning ceremony with crown or tiara, sash, suit brooch and trophy.'),
          ('How long are the modeling courses?','Regular batch: 4 months. Weekend batch: 6 months. Classes are in person in Bengaluru.'),
          ('Do I need a specific height or body type?','No. IFM trains models of all backgrounds and body types; your counsellor will talk through which categories — runway, commercial or pageant — suit you best.')]
    fq = seo_faqs('modeling-courses-bangalore.html') + fq
    body = f'''<main id="main">
{phero('Modeling Courses<br>in Bangalore','Female, male and kids &amp; teen modeling — runway, commercial and pageant training that ends with a portfolio and a grand-finale runway at a 5-star hotel.',[('courses.html','Courses'),'Modeling'],'assets/fig/g-runway.webp','Modeling',f'<a class="btn btn--cta" href="#enquire">Enquire now</a><a class="btn btn--ghost" href="#finale">See the grand finale</a>',
 '<dl class="facts"><div><dt>Programmes</dt><dd>Female · Male · Kids &amp; Teen</dd></div><div><dt>Duration</dt><dd>4 mo · 6 mo</dd></div><div><dt>Kids from</dt><dd>Age 4+</dd></div><div><dt>Includes</dt><dd>Portfolio shoot</dd></div><div><dt>Ends with</dt><dd>5-star grand finale</dd></div></dl>',pos='50% 24%')}
<section class="sec" id="female"><span id="male"></span><span id="kids"></span><div class="wrap"><div class="sec-head"><h2 class="h2">Modeling classes in<br>Bangalore for every age</h2><p>When you compare modeling institutes in Bangalore, check that the class suits your age and goals. Our modeling training in Bangalore has separate classes for women, men, and kids and teens.</p></div>{tabs}</div></section>
<section class="sec sec--ink" id="curriculum"><div class="wrap split split--top"><div><h2 class="h2">Modeling<br>curriculum</h2><p class="muted mt-s">Taught through practice sessions, rehearsals and live events — not slides.</p><p class="muted mt-s">Choosing the best modeling institute in Bangalore? Visit, meet the trainers and ask for the full modeling course fees in Bangalore in writing. Once trained, you can also register with our <a class="gold" href="modeling-agency-bangalore.html">modeling agency</a>.</p></div><ul class="ticks ticks--2">{''.join(f'<li>{t}</li>' for t in topics)}</ul></div></section>
<section class="sec sec--gold" id="finale">
 <div class="wrap">
  <div class="sec-head"><div><h2 class="display" style="font-size:clamp(36px,5.5vw,76px)">The Grand<br>Finale</h2></div><p>Included with every modeling course — your training ends the way a career begins, on a real runway with a crown.</p></div>
  <div class="finale">{fin}</div>
 </div>
</section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2 class="h2">From our<br>runways</h2><p>Panache Summer Runway — IFM's own fashion week for students.</p></div><div class="grid g2"><div class="yt" data-id="tweUdn1CY34" data-title="IFM runway show"><button aria-label="Play video">{I['play']}</button></div><div class="yt" data-id="3UYTVfc6vTk" data-title="IFM runway show"><button aria-label="Play video">{I['play']}</button></div></div><p class="mt-m"><a class="link-arrow" href="runway-shows.html">All runway shows →</a></p></div></section>
{vidrow('Inside our<br>modeling classes','Ramp walk, posing and grooming sessions at IFM.',[('2i-IQnqiJzs','Ramp walk for freshers'),('uSpE0Gh2gJA','Head ramp twists and turns'),('LGJnRTUstMg','Catwalk training'),('qIjZbe-cfx4','Grooming session'),('42brOeg4eA4','Choreography with Keerthana'),('fRho9fcXyOA','Personality development'),('ohuKIsg0BcE','Posing for the camera'),('1plPyv985hk','Male model training'),('K0IQe3isC9s','Male modeling course'),('sNQJRNasTFU','Jewellery show rehearsal')])}
<section class="sec sec--ink"><div class="wrap split split--top"><h2 class="h2">Modeling<br>FAQs</h2>{faq(fq)}</div></section>
{spotlight('model')}
</main>'''
    return head('modeling-courses-bangalore.html',faqs=fq) + header('modeling-courses-bangalore.html') + body + footer()
PAGES['modeling-courses-bangalore.html'] = modelling

# ---------------------------------------------------------------- FILM MAKING & DIRECTION
def filmmaking():
    tracks = [('Foundation','For beginners','Scriptwriting, direction, cinematography and editing — the full pipeline, from the first idea to the final cut.'),
              ('Advanced','For students with prior experience or education','Advanced direction, cinematography, sound design and post-production.'),
              ('Specialised','Focused electives','Screenwriting, documentary film making and acting for film.')]
    tr = ''.join(f'<article class="card rv"><h3 class="h3 gold">{t}</h3><span class="card__sub">{s}</span><p>{d}</p></article>' for t,s,d in tracks)
    curriculum = ['Story development and screenwriting','Film direction and shot design','Cinematography, camera and lighting','Production planning, casting and crew roles','Location sound and sound design','Editing and post-production','Collaborative short-film production and release']
    curriculum_items = ''.join(f'<li>{topic}</li>' for topic in curriculum)
    beyond = [('film','Film screenings &amp; discussions','Watch and break down films — sometimes with the filmmakers themselves.'),('star','Talent hunts &amp; showcases','Present your work to peers, faculty and industry professionals.'),('mic','Masterclasses','Guest lectures and workshops by filmmakers, actors and technicians, including the business side of cinema.'),('mask','Drama club &amp; theatre','Theatre productions that sharpen your work with actors.')]
    by = ''.join(f'<article class="rv"><span class="icon">{I[ic]}</span><h3 class="h3 mt-s">{t}</h3><p class="mt-s" style="font-size:14.5px">{d}</p></article>' for ic,t,d in beyond)
    fq = [('What is the difference between the film making and film direction courses?','Film Making covers the whole craft — writing, camera, editing and sound. Film Direction focuses on leading the set: shot design, working with actors and directing IFM-produced short films.'),
          ('Will I make a film during the course?','Yes. Students work on short film projects across pre-production, shooting and post-production, and direction students direct films produced by IFM.'),
          ('Do you offer internships?','Yes — internships and placements are facilitated through IFM\'s industry ties.'),
          ('How long is the film making course?','Regular batch: 4 months. Weekend batch: 6 months. In person.')]
    fq = seo_faqs('film-academy-bangalore.html') + [fq[-1]]
    body = f'''<main id="main">
{phero('Film Academy<br>in Bangalore','Learn the craft of cinema by making it — write, shoot, direct and cut short films with industry professionals beside you.',[('courses.html','Courses'),'Film Making'],'course-filmmaking.webp','Film Making Courses',f'<a class="btn btn--cta" href="#enquire-side">Enquire now</a><a class="btn btn--ghost" href="#curriculum">View curriculum</a>',
 '<dl class="facts"><div><dt>Tracks</dt><dd>Foundation · Advanced · Specialised</dd></div><div><dt>Duration</dt><dd>4 mo · 6 mo</dd></div><div><dt>Mode</dt><dd>In person</dd></div><div><dt>You make</dt><dd>Short films</dd></div><div><dt>After</dt><dd>Internships &amp; placements</dd></div></dl>',pos='50% 28%')}
<section class="sec"><div class="wrap split split--top">
 <div>
  <h2 class="h2">Film making courses<br>in Bangalore</h2>
  <div class="prose mt-m muted"><p>IFM is a film making training institute in Bangalore where you learn by finishing films. Our film making classes in Bangalore cover writing, camera, sound and editing, and every student works through a real production.</p><p>Looking at film making institutes in Bangalore? The best film institute in Bangalore for you is one with real shoot days, working mentors and a film of your own at the end. Choose the track that fits your experience.</p></div>
  <div class="grid mt-m">{tr}</div>
  <h2 class="h2 mt-l" id="curriculum">Film making curriculum</h2>
  <ul class="ticks ticks--2 mt-m">{curriculum_items}</ul>
  <h2 class="h2 mt-l" id="direction">Want to direct?</h2>
  <div class="prose mt-s muted"><p>Direction students lead the set on short films produced by IFM. It has its own course, with its own curriculum.</p></div>
  <p class="mt-m"><a class="btn btn--ghost" href="film-direction-course-bangalore.html">See the film direction course</a></p>
 </div>
 <aside class="panel panel--sticky" id="enquire-side">{enquiry_form('film','film-making','Get the brochure &amp; fees',submit='Send me details')}</aside>
</div></section>
<section class="sec sec--ink" id="pipeline"><div class="wrap"><div class="sec-head"><h2 class="h2">Script<br>to screen</h2><p>Every student goes through all three stages of a real production.</p></div>
 <div class="pipe"><div><span class="stage">01 · Pre-production</span><h3 class="h3">Write &amp; plan</h3><p class="muted">Story, screenplay, shot lists, casting and scheduling.</p></div><div><span class="stage">02 · Production</span><h3 class="h3">Shoot</h3><p class="muted">Direction, cinematography, lighting and sound on set.</p></div><div><span class="stage">03 · Post-production</span><h3 class="h3">Cut &amp; finish</h3><p class="muted">Editing, sound design and the final release.</p></div></div>
</div></section>
<section class="sec"><div class="wrap"><h2 class="h2">Beyond<br>the classroom</h2><div class="grid g4 mt-l">{by}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="grid g2">{yt('RG0Ofwk9qgY','Manu, IFM student short film')}<div><h2 class="h2">Made at IFM</h2><p class="lead mt-s">Student films and in-house productions — released on the IFM Indian Film Makers YouTube channel.</p><a class="btn btn--ghost mt-m" href="{YT}" target="_blank" rel="noopener">Watch on YouTube</a></div></div></div></section>
<section class="sec sec--gold"><div class="wrap"><div class="sec-head"><h2 class="h2">Your<br>mentors</h2><p>Directors and educators who work in the industry.</p></div>{mentors_grid()}</div></section>
<section class="sec"><div class="wrap split split--top"><h2 class="h2">Film making<br>FAQs</h2>{faq(fq)}</div></section>
{spotlight('film-b')}
</main>'''
    return head('film-academy-bangalore.html',faqs=fq) + header('film-academy-bangalore.html') + body + footer()
PAGES['film-academy-bangalore.html'] = filmmaking

# ---------------------------------------------------------------- WORKSHOP
def workshop():
    days = [('Story','Find an idea and write a one-page script.'),('Plan','Shot list, roles and a mini schedule.'),('Shoot','Direct, act and operate camera as a crew.'),('Cut','Edit, add sound and screen the film together.')]
    d = ''.join(f'<li><h4>{t}</h4><p>{x}</p></li>' for t,x in days)
    body = f'''<main id="main">
{phero('Film Making<br>Workshop','A short, hands-on intensive where you go from idea to finished short film — the fastest way to find out if film making is for you.',[('courses.html','Courses'),'Workshop'],'assets/fig/hero.webp','Next batch: dates announced soon',f'<a class="btn btn--cta" href="#register">Register interest</a><a class="btn btn--ghost" href="#curriculum">View curriculum</a>',pos='62% 28%')}
<section class="sec"><div class="wrap split split--top">
 <div>
  <h2 class="h2" id="curriculum">Workshop curriculum</h2>
  <ol class="journey journey--4 mt-m">{d}</ol>
  <div class="grid g2 mt-l">
   <div class="card"><h3 class="h3 gold">Who it's for</h3><p>Beginners, college students, content creators and anyone curious about making films.</p></div>
   <div class="card"><h3 class="h3 gold">You'll leave with</h3><p>A short film made with your batch and a clear idea of which full course fits you next.</p></div>
  </div>
  <p class="note mt-m">Dates, duration and fee for the next workshop are announced on Instagram and WhatsApp first. Register interest and we'll message you as soon as they're out.</p>
 </div>
 <aside class="panel panel--sticky" id="register">{enquiry_form('workshop','workshop','Register interest',compact=True,submit='Notify me')}</aside>
</div></section>
{spotlight('ws-b')}
</main>'''
    return head('film-making-workshop.html','Film Making Workshop in Bengaluru | IFM Film Institute','A hands-on film making workshop in Bengaluru: write, plan, shoot and edit a short film with your batch. Register interest for the next dates.') + header('film-making-workshop.html') + body + footer()
PAGES['film-making-workshop.html'] = workshop
