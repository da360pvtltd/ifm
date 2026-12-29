# SEO layer: meta tags, structured data, sitemap, robots and redirects.
# Copy for the seven keyword pages lives in seo_data.json (from the "IFM Institute _ SEO" workbook).
import html, json, os, re

BASE = 'https://ifmfilminstitute.in'
_here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_here, 'seo_data.json'), encoding='utf-8') as f:
    _data = json.load(f)
META, _FAQS = _data['pages'], _data['faqs']

# page: (breadcrumb label, parent page, schema.org page type, share image)
PAGE_INFO = {
 'index.html': ('Home', None, 'WebPage', 'assets/fig/hero.webp'),
 'acting-academy-bangalore.html': ('About', None, 'AboutPage', 'assets/fig/g-award.webp'),
 'courses.html': ('Courses', None, 'CollectionPage', 'assets/img/course-acting.webp'),
 'acting-classes-bangalore.html': ('Acting Classes', 'courses.html', 'WebPage', 'assets/img/course-acting.webp'),
 'film-academy-bangalore.html': ('Film Making', 'courses.html', 'WebPage', 'assets/fig/pr-1.webp'),
 'film-direction-course-bangalore.html': ('Film Direction', 'courses.html', 'WebPage', 'assets/fig/pr-1.webp'),
 'modeling-courses-bangalore.html': ('Modeling Courses', 'courses.html', 'WebPage', 'assets/fig/g-runway.webp'),
 'film-making-workshop.html': ('Workshop', 'courses.html', 'WebPage', 'assets/fig/hero.webp'),
 'modeling-agency-bangalore.html': ('Modeling Agency', None, 'WebPage', 'assets/fig/g-runway.webp'),
 'life-at-ifm.html': ('Life @IFM', None, 'WebPage', 'assets/fig/hero.webp'),
 'runway-shows.html': ('Runway Shows', 'life-at-ifm.html', 'WebPage', 'assets/fig/g-runway.webp'),
 'gallery.html': ('Gallery', None, 'CollectionPage', 'assets/fig/g-award.webp'),
 'our-stars.html': ('Our Alumni & Stars', None, 'CollectionPage', 'assets/fig/hero.webp'),
 'clients.html': ('Brands & Media', 'acting-academy-bangalore.html', 'WebPage', 'assets/fig/g-runway.webp'),
 'blog.html': ('Blog', 'acting-academy-bangalore.html', 'CollectionPage', 'assets/fig/hero.webp'),
 'contact.html': ('Contact', None, 'ContactPage', 'assets/img/course-acting.webp'),
 'privacy-policy.html': ('Privacy Policy', None, 'WebPage', 'assets/fig/hero.webp'),
 'terms.html': ('Terms & Conditions', None, 'WebPage', 'assets/fig/hero.webp'),
}
NOINDEX = {'404.html', 'site-audit.html'}
NOT_IN_SITEMAP = NOINDEX | {'privacy-policy.html', 'terms.html'}   # legal pages are still drafts

def page_url(page):
    return BASE + '/' + ('' if page == 'index.html' else page[:-5])

def seo_faqs(page):
    """Workbook FAQs for a page as HTML-safe (question, answer) pairs."""
    return [(html.escape(q, quote=False), html.escape(a, quote=False)) for q, a in _FAQS[page]]

def _plain(s):
    return html.unescape(re.sub('<[^>]+>', '', s))

def meta_tags(page, title=None, desc=None):
    m = META.get(page, {})
    title, desc = m.get('title', title), m.get('description', desc)
    e, url = html.escape, page_url(page)
    img = f"{BASE}/{PAGE_INFO.get(page, PAGE_INFO['index.html'])[3]}"
    out = [f'<title>{e(title, quote=False)}</title>', f'<meta name="description" content="{e(desc)}">']
    if m.get('keywords'):
        out.append(f'<meta name="keywords" content="{e(", ".join(m["keywords"]))}">')
    if page in NOINDEX:
        out.append('<meta name="robots" content="noindex">')
        return '\n'.join(out)
    out += [
     f'<link rel="canonical" href="{url}">',
     '<meta property="og:type" content="website">',
     '<meta property="og:site_name" content="IFM Film Institute">',
     '<meta property="og:locale" content="en_IN">',
     f'<meta property="og:title" content="{e(m.get("og_title", title))}">',
     f'<meta property="og:description" content="{e(m.get("og_description", desc))}">',
     f'<meta property="og:url" content="{url}">',
     f'<meta property="og:image" content="{img}">',
     '<meta name="twitter:card" content="summary_large_image">',
     f'<meta name="twitter:title" content="{e(m.get("twitter_title", title))}">',
     f'<meta name="twitter:description" content="{e(m.get("twitter_description", desc))}">',
     f'<meta name="twitter:url" content="{url}">',
     f'<meta name="twitter:image" content="{img}">',
    ]
    return '\n'.join(out)

def json_ld(page, org, title=None, desc=None, faqs=None):
    if page in NOINDEX:
        return ''
    m = META.get(page, {})
    label, parent, kind, img = PAGE_INFO[page]
    url, org_id, site_id = page_url(page), BASE + '/#organization', BASE + '/#website'
    trail = [('Home', 'index.html')]
    if parent:
        trail.append((PAGE_INFO[parent][0], parent))
    if page != 'index.html':
        trail.append((label, page))
    graph = [
     {'@type': 'WebSite', '@id': site_id, 'url': BASE + '/', 'name': 'IFM Film Institute', 'inLanguage': 'en-IN', 'publisher': {'@id': org_id}},
     {'@type': ['EducationalOrganization', 'LocalBusiness'], '@id': org_id, 'url': BASE + '/', **org},
     {'@type': 'ImageObject', '@id': url + '#primaryimage', 'url': f'{BASE}/{img}', 'contentUrl': f'{BASE}/{img}'},
     {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': n, 'item': page_url(p)} for i, (n, p) in enumerate(trail, 1)]},
     {'@type': kind, '@id': url + '#webpage', 'url': url, 'name': m.get('title', title), 'description': m.get('description', desc),
      'inLanguage': 'en-IN', 'isPartOf': {'@id': site_id}, 'about': {'@id': org_id},
      'primaryImageOfPage': {'@id': url + '#primaryimage'}, 'breadcrumb': {'@id': url + '#breadcrumb'}},
    ]
    if faqs:
        graph.append({'@type': 'FAQPage', '@id': url + '#faq', 'isPartOf': {'@id': url + '#webpage'}, 'mainEntity': [
          {'@type': 'Question', 'name': _plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': _plain(a)}} for q, a in faqs]})
    body = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/')
    return f'<script type="application/ld+json">{body}</script>'

# Old address -> new page (301). Sources: the live WordPress page sitemap, plus the
# "-in-bangalore" spellings from the workbook's URL Structure tab.
REDIRECTS = {
 'index.html': ['home'],
 'acting-academy-bangalore.html': ['about-us-ifm-film-institute', 'about-us', 'acting-academy-in-bangalore', 'about-acting-academy-in-bangalore'],
 'courses.html': ['film-institute-in-bangalore-ifm-film-institute'],
 'acting-classes-bangalore.html': ['acting-courses', 'acting-classes-in-bangalore'],
 'film-academy-bangalore.html': ['film-making-direction-courses', 'film-making-courses-film-institute-ifm-film', 'film-academy-in-bangalore'],
 'film-direction-course-bangalore.html': ['film-direction-course-in-bangalore'],
 'modeling-courses-bangalore.html': ['modelling', 'modeling-courses-in-bangalore'],
 'modeling-agency-bangalore.html': ['modeling-agency-in-bangalore'],
 'film-making-workshop.html': ['acting-and-film-making-activities'],
 'life-at-ifm.html': ['classroom-activities'],
 'runway-shows.html': ['ifm-runway-shows'],
 'our-stars.html': ['meet-ifms-stars', 'ajay', 'ramiz', 'divya-suresh', 'chinmayee'],
 'clients.html': ['our-clients'],
 'contact.html': ['film-institute-in-bangalore-contact-us', 'admission-inquiry'],
}

def sitemap(pages):
    urls = ''.join(f'  <url><loc>{page_url(p)}</loc></url>\n' for p in PAGE_INFO if p in pages and p not in NOT_IN_SITEMAP)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'

def robots():
    # sitemap_index.xml is the WordPress one, which still lists the blog archive.
    return f'''User-agent: *
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php

Sitemap: {BASE}/sitemap.xml
Sitemap: {BASE}/sitemap_index.xml
'''

def htaccess():
    rules = '\n'.join(f'RewriteRule ^(?:{"|".join(olds)})/?$ {page_url(p)} [R=301,L]' for p, olds in REDIRECTS.items())
    return f'''# Generated by build/seo.py. If the server already has an .htaccess (WordPress does),
# paste this block ABOVE the existing rules instead of replacing the file.
# BEGIN IFM
DirectoryIndex index.html index.php
<IfModule mod_rewrite.c>
RewriteEngine On

# One host, https only
RewriteCond %{{HTTP_HOST}} ^www\\.ifmfilminstitute\\.in$ [NC]
RewriteRule ^(.*)$ {BASE}/$1 [R=301,L]

# Old addresses
{rules}

# /page.html -> /page
RewriteCond %{{THE_REQUEST}} \\s/index\\.html[\\s?]
RewriteRule ^index\\.html$ {BASE}/ [R=301,L]
RewriteCond %{{THE_REQUEST}} \\s/[^\\s?]+\\.html[\\s?]
RewriteCond %{{REQUEST_FILENAME}} -f
RewriteRule ^([^/]+)\\.html$ {BASE}/$1 [R=301,L]

# /page/ -> /page, then serve page.html
RewriteCond %{{DOCUMENT_ROOT}}/$1.html -f
RewriteRule ^([^/.]+)/$ {BASE}/$1 [R=301,L]
RewriteCond %{{DOCUMENT_ROOT}}/$1.html -f
RewriteRule ^([^/.]+)$ $1.html [L]
</IfModule>
# END IFM
'''

def write_files(root, pages):
    for name, text in (('sitemap.xml', sitemap(pages)), ('robots.txt', robots()), ('.htaccess', htaccess())):
        with open(os.path.join(root, name), 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print('built', name)
