# Film direction and modeling agency landing pages
from partials import *
from pages_b import PAGES, casting_form

# ---------------------------------------------------------------- FILM DIRECTION
def direction():
    page = 'film-direction-course-bangalore.html'
    fq = seo_faqs(page)
    learn = ['Reading a script and planning its visual style','Storyboarding, shot lists and shot design','Scene blocking and camera angles','Rehearsing and guiding actors','Running a set with a real crew','Editing rhythm and the final cut']
    steps = [('Enquire','Tell us your goals by call, WhatsApp or the form.'),('Counselling','Talk through batches, dates and course fees.'),('Plan','Script, storyboard and shot list.'),('Direct','Lead the cast and crew on an IFM-produced short film.'),('Show','Leave with a directing credit for your portfolio.')]
    journey = ''.join(f'<li><h4>{t}</h4><p>{d}</p></li>' for t,d in steps)
    body = f'''<main id="main">
{phero('Film Direction<br>Course in Bangalore','Direct real scenes, not just exercises. Plan the shots, guide the actors and lead a crew on a short film produced by IFM.',[('courses.html','Courses'),'Film Direction'],'course-direction.webp','Film Direction',f'<a class="btn btn--cta" href="#enquire-side">Enquire now</a><a class="btn btn--ghost" href="#curriculum">What you will learn</a>',
 '<dl class="facts"><div><dt>Duration</dt><dd>4 mo · 6 mo</dd></div><div><dt>Batches</dt><dd>Regular · Weekend</dd></div><div><dt>Mode</dt><dd>In person</dd></div><div><dt>You make</dt><dd>A short film you direct</dd></div></dl>',pos='50% 36%')}
<section class="sec"><div class="wrap split split--top">
 <div>
  <h2 class="h2">Learn direction<br>by directing</h2>
  <div class="prose mt-m muted"><p>Our film direction classes in Bangalore are built around the set. You study how a script becomes shots, then practise it with actors, a camera and a crew. IFM produces films for direction students to direct, so you finish with work you can show.</p><p>Comparing film direction institutes in Bangalore? The best film direction course in Bangalore for you is the one that puts you in the director's chair, so ask every institute how many real shoot days you get and whether you leave with your own film.</p></div>
  <h2 class="h2 mt-l" id="curriculum">What you<br>will learn</h2>
  <ul class="ticks ticks--2 mt-m">{''.join(f'<li>{x}</li>' for x in learn)}</ul>
  <h2 class="h2 mt-l">Who can join</h2>
  <div class="prose mt-s muted"><p>Beginners are welcome, and you do not need a film degree. College students and working professionals can choose the weekend batch. For current film direction course fees in Bangalore, <a class="gold" href="#enquire-side">ask for the brochure</a>. If you want to cover camera, sound and editing in more depth, see our <a class="gold" href="film-academy-bangalore.html">film making courses in Bangalore</a>.</p></div>
 </div>
 <aside class="panel panel--sticky" id="enquire-side">{enquiry_form('direction','film-direction','Get the brochure &amp; fees',submit='Send me details')}</aside>
</div></section>
<section class="sec sec--ink"><div class="wrap"><div class="sec-head"><h2 class="h2">How it<br>works</h2><p>From your first call to your first directing credit.</p></div><ol class="journey">{journey}</ol></div></section>
<section class="sec"><div class="wrap"><div class="grid g2">{yt('1PcKF-ib4D0','Antibiotic, short film directed by IFM students')}<div><h2 class="h2">Made at IFM</h2><p class="lead mt-s">Student films and in-house productions, released on the IFM Indian Film Makers YouTube channel.</p><a class="btn btn--ghost mt-m" href="{YT}" target="_blank" rel="noopener">Watch on YouTube</a></div></div></div></section>
<section class="sec sec--gold"><div class="wrap"><div class="sec-head"><h2 class="h2">Your<br>mentors</h2><p>Directors and educators who work in the industry.</p></div>{mentors_grid()}</div></section>
<section class="sec"><div class="wrap split split--top"><h2 class="h2">Film direction<br>FAQs</h2>{faq(fq)}</div></section>
{spotlight('direction-b')}
</main>'''
    return head(page, faqs=fq) + header(page) + body + footer()
PAGES['film-direction-course-bangalore.html'] = direction

# ---------------------------------------------------------------- MODELING AGENCY
def agency():
    page = 'modeling-agency-bangalore.html'
    fq = seo_faqs(page)
    talent = [('Female models','Runway, fashion, print, jewelry and beauty campaigns.','female-modelling','assets/img/gal-red-gown.webp','50% 10%'),
              ('Male models','Commercial, fashion and runway work, from catalogues to TV ads.','male-modelling','assets/fig/star-ajay.webp','50% 12%'),
              ('Kids &amp; teen models','Young talent aged 4 and above. A parent or guardian makes every enquiry.','kids-teen-modelling','assets/fig/g-lineup.webp','50% 14%')]
    cards = ''.join(f'<article class="ccard rv"><a class="ccard__img" href="contact.html?course={c}#enquire" tabindex="-1" aria-hidden="true"><img src="{img}" alt="" loading="lazy" style="object-position:{pos}"></a><div class="ccard__body"><h3 class="h3">{t}</h3><p>{d}</p><div class="ccard__foot"><a class="link-arrow" href="contact.html?course={c}#enquire">Register interest</a></div></div></article>' for t,d,c,img,pos in talent)
    steps = [('Learn the basics','Get comfortable with posing, walking and the camera.'),('Build a portfolio','Clean, natural photos that show your range.'),('Register','Call, WhatsApp or visit for a profile check.'),('Get matched','We suggest your category: runway, commercial, catalogue or print.'),('Go to castings','Your profile is shared when a brief fits.')]
    journey = ''.join(f'<li><h4>{t}</h4><p>{d}</p></li>' for t,d in steps)
    body = f'''<main id="main">
{phero('Modeling Agency<br>in Bangalore','Trained male, female and kids talent for brand shoots, TV ads, catalogues and runway shows, backed by an institute that has worked with models since 1995.',['Modeling Agency'],'assets/fig/g-ipl.webp','IFM Modeling Agency',f'<a class="btn btn--cta" href="#cast">Book talent</a><a class="btn btn--ghost" href="#join">Join as a model</a>',pos='50% 16%')}
<section class="sec--tight" style="padding-block:72px"><div class="wrap stats">
 <div class="stat"><b data-count="3000" data-suffix="+">3,000+</b><span>Models from IFM</span></div>
 <div class="stat"><b data-count="500" data-suffix="+">500+</b><span>Brand collaborations</span></div>
 <div class="stat"><b>1995</b><span>Founded</span></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
 <div class="sec-head"><h2 class="h2">Male, female<br>and kids models</h2><p>Brands comparing the top modeling agencies in Bangalore usually want one thing: talent that is ready for set. Ours train at IFM first.</p></div>
 <div class="grid g3">{cards}</div>
 <div class="prose mt-l muted"><p>You do not need separate male modeling agencies in Bangalore and kids modeling agencies in Bangalore for one campaign. IFM covers men, women, teens and children, and also runs <a class="gold" href="modeling-courses-bangalore.html">modeling courses in Bangalore</a> for freshers who want training before they audition.</p></div>
</div></section>
<section class="sec sec--ink" id="cast"><div class="wrap split split--top">
 <div><h2 class="h2">Book<br>talent</h2><p class="lead mt-s">Tell us the brief and we'll share matching profiles.</p><ul class="ticks mt-m"><li>TV commercials and digital brand ads</li><li>Print, catalogue and e-commerce shoots</li><li>Runway shows and fashion events</li><li>Kids and teen casting</li></ul><p class="mt-m"><a class="link-arrow" href="clients.html">See brands we've worked with</a></p></div>
 <div class="panel">{casting_form('ag')}</div>
</div></section>
{vidrow('On real<br>shoots','Ads and brand shoots with IFM models.',[('LYH5Cop8gf4','Abhushan Jewellery ad shoot'),('hYVRbXWFT2Q','PC Chandra Jewellers shoot'),('V6AOeQpTGLM','Rishi, cast for a commercial'),('R1NsMyaiFow','Saree shoot'),('KAmPCkFxdQg','Street walk shoot'),('9NrB9IIfVDk','Male street fashion'),('tHJoSE4sfIw','GRT Jewellery shoot'),('FUblj4KhmSc','Popular Finance ad shoot')])}
<section class="sec" id="join"><div class="wrap"><div class="sec-head"><h2 class="h2">New to<br>modeling?</h2><p>The best modeling agencies in Bangalore help freshers prepare. Here is how you start with us.</p></div><ol class="journey">{journey}</ol><div class="flex mt-l"><a class="btn btn--cta" href="#enquire">Register with IFM</a><a class="btn btn--ghost" href="runway-shows.html">See our runway shows</a></div></div></section>
<section class="sec sec--ink"><div class="wrap split split--top"><h2 class="h2">Modeling agency<br>FAQs</h2>{faq(fq)}</div></section>
{spotlight('agency')}
</main>'''
    return head(page, faqs=fq) + header(page) + body + footer()
PAGES['modeling-agency-bangalore.html'] = agency
