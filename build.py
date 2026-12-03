import json, html, pathlib, shutil, re

root = pathlib.Path(__file__).parent
dist = root / 'dist'
projects = json.loads((root / 'projects.json').read_text(encoding='utf-8'))
projects.sort(key=lambda project: project['kind'] != 'Selected film')
origin = 'https://bigmo202634.github.io/portfolio'

def esc(value): return html.escape(value, quote=True)

def shell(title, description, body, path=''):
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#111310"><meta name="description" content="{esc(description)}"><title>{esc(title)} · BIG MO</title><link rel="canonical" href="{origin}/{path}"><meta property="og:type" content="website"><meta property="og:title" content="{esc(title)} · BIG MO"><meta property="og:description" content="{esc(description)}"><meta property="og:url" content="{origin}/{path}"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css?v=showreel60"><script type="application/ld+json">{json.dumps({'@context':'https://schema.org','@type':'Person','name':'Oluwatimileyin Ayomide Aina','alternateName':'BIG MO','jobTitle':'Senior Video Editor, AI Filmmaker and Creative Producer','email':'a.oluwatimileyin26@gmail.com','sameAs':['https://www.instagram.com/bigmowithai/','https://www.instagram.com/createwitmotion/','https://www.instagram.com/cinematicrealty.ng/','https://www.youtube.com/@theforgecentury']})}</script></head><body><a class="skip" href="#main">Skip to content</a><header class="site-header"><a class="brand" href="/" aria-label="BIG MO home">BIG MO<span class="brand-dot">.</span></a><nav aria-label="Primary navigation"><a href="/#work">Work</a><a href="/#about">About</a><a href="/#innovation">AI & innovation</a><a href="/#contact">Contact</a></nav><a class="header-contact" href="mailto:a.oluwatimileyin26@gmail.com?subject=Portfolio%20enquiry">Let's talk <span aria-hidden="true">↗</span></a></header>{body}<footer class="footer"><span>BIG MO<span class="brand-dot">.</span></span><span>Creative production from Lagos, available worldwide.</span><a href="mailto:a.oluwatimileyin26@gmail.com">Get in touch ↗</a><small>© 2026 Oluwatimileyin Ayomide Aina</small></footer></body></html>'''
    return page.replace('href="/', 'href="/portfolio/').replace('src="/', 'src="/portfolio/').replace('poster="/', 'poster="/portfolio/')

cards = ''.join(f'''<a class="project-card {p['tone']}" href="/work/{p['slug']}/" data-category="{esc(p['category'])}"><div class="card-art{' has-poster' if p.get('poster') else ''}">{f'<img src="/cover-{esc(p["poster"])}.jpg" alt="" loading="lazy">' if p.get('poster') else ''}<span class="art-top">{esc(p['kind'])}</span><span class="art-title">{esc(p['title'])}</span><span class="art-bottom">View project <span aria-hidden="true">↗</span></span></div><div class="card-caption"><span>{esc(p['category'])}</span><h3>{esc(p['title'])}</h3><p>{esc(p['summary'])}</p></div></a>''' for p in projects)
categories = ['All work','AI Filmmaking','Real Estate','Commercials and Advertising','Documentaries','Cinematography','Broadcast Production']
filters = ''.join(f'<button class="filter {"active" if i==0 else ""}" type="button" data-filter="{esc(c)}" aria-pressed="{str(i==0).lower()}">{esc(c)}</button>' for i,c in enumerate(categories))

home = f'''<main id="main"><section class="hero"><div class="hero-top"><span class="eyebrow">Independent creative practice / Lagos → Worldwide</span><span class="availability"><i></i> Open to enquiries</span></div><div class="hero-copy"><p class="overline">Editor · Filmmaker · Creative producer</p><h1>Ideas deserve<br><em>to move people.</em></h1><p class="hero-description">I'm BIG MO. I shape films, campaigns and digital stories with a filmmaker's eye and an editor's instinct.</p><div class="hero-actions"><a class="button button-light" href="#work">Explore selected work <span aria-hidden="true">↗</span></a><a class="text-link" href="#showreel">Watch preview <span aria-hidden="true">↘</span></a></div></div><div class="hero-foot"><span>Oluwatimileyin Ayomide Aina</span><span>Scroll to explore <span aria-hidden="true">↓</span></span></div><div class="hero-graphic" aria-hidden="true"><span class="ring ring-one"></span><span class="ring ring-two"></span><span class="ring ring-three"></span><span class="graphic-core"></span></div></section>
<section id="showreel" class="reel-section section-pad"><div class="section-heading"><span class="eyebrow">60-second showreel</span><h2>Stories in<br><em>motion.</em></h2><p>A 60-second cut across commercial storytelling, property campaigns, aerial cinematography and AI marketing.</p></div><div class="reel-frame"><video controls playsinline preload="metadata" poster="/cover-showreel.jpg" aria-label="BIG MO 60-second showreel"><source src="/big-mo-showreel-60s.mp4" type="video/mp4">Your browser does not support video playback.</video></div><p class="reel-note">Selected original exports, edited into one reel.</p></section>
<section id="work" class="work-section section-pad"><div class="section-heading work-intro"><div><span class="eyebrow">Selected practice</span><h2>Work with<br><em>range and purpose.</em></h2></div><p>Watch selected films and explore the creative channels and product projects behind my practice. Original exports and further production details will deepen these case studies over time.</p></div><div class="filters" role="group" aria-label="Filter projects">{filters}</div><div class="project-grid">{cards}</div><p id="empty-state" class="empty-state" hidden>No projects in this category yet.</p></section>
<section id="about" class="about-section section-pad"><div class="about-marker"><span class="eyebrow">The person behind the frame</span><span class="big-asterisk" aria-hidden="true">✳</span></div><div class="about-copy"><h2>Built on craft.<br><em>Driven by curiosity.</em></h2><p>I'm Oluwatimileyin Ayomide Aina, a Lagos-based video editor, filmmaker and creative producer with 9+ years in media production and 4+ years of drone cinematography experience.</p><p>My work spans real estate, commercial content, long-form storytelling, livestream production and AI-assisted filmmaking. I bring production thinking into the edit, and editing thinking onto the set.</p><div class="skill-row"><span>Film & cinematography</span><span>Editing & colour</span><span>AI video workflows</span><span>Broadcast production</span></div><a class="underlined" href="mailto:a.oluwatimileyin26@gmail.com?subject=CV%20request">Request my CV ↗</a></div></section>
<section id="innovation" class="innovation-section section-pad"><div class="innovation-heading"><span class="eyebrow">AI & innovation</span><h2>New tools.<br><em>Same eye for story.</em></h2><p>I explore generative production and editing automation as extensions of the creative process. My AI filmmaking practice sits alongside Framework AI and Glorycast Live, two projects concerned with production workflows.</p></div><div class="innovation-links"><a href="/work/ai-filmmaking/"><span>01 / Creative practice</span><strong>AI filmmaking</strong><span aria-hidden="true">↗</span></a><a href="/work/framework-ai/"><span>02 / Editing systems</span><strong>Framework AI</strong><span aria-hidden="true">↗</span></a><a href="/work/glorycast-live/"><span>03 / Broadcast tools</span><strong>Glorycast Live</strong><span aria-hidden="true">↗</span></a></div></section>
<section id="contact" class="contact-section section-pad"><span class="eyebrow">Next collaboration</span><h2>Have something<br><em>in mind?</em></h2><p>For remote roles, creative partnerships and production enquiries, tell me what you're building.</p><a class="contact-email" href="mailto:a.oluwatimileyin26@gmail.com?subject=Let's%20work%20together">Let's make it happen <span aria-hidden="true">↗</span></a><div class="contact-socials"><a href="mailto:a.oluwatimileyin26@gmail.com">Email ↗</a><a href="https://wa.me/2347060994604" target="_blank" rel="noopener noreferrer">WhatsApp ↗</a><a href="https://www.instagram.com/bigmowithai/" target="_blank" rel="noopener noreferrer">Instagram ↗</a></div></section></main><script src="/script.js" defer></script>'''
(dist/'index.html').write_text(shell('Senior Video Editor & AI Filmmaker','BIG MO is a Lagos-based senior video editor, AI filmmaker and creative producer available for remote work worldwide.',home),encoding='utf-8')

for p in projects:
    video = f'''<section class="video-section section-pad"><div><span class="eyebrow">Watch the film</span><h2>The work,<br><em>in motion.</em></h2><p>Original project export, hosted here for direct playback.</p></div><div class="video-frame"><video controls playsinline preload="metadata" poster="/cover-{esc(p['poster'])}.jpg"><source src="/{esc(p['localVideo'])}.mp4" type="video/mp4">Your browser does not support video playback.</video></div></section>''' if p.get('localVideo') else (f'''<section class="video-section section-pad"><div><span class="eyebrow">Watch the film</span><h2>The work,<br><em>in motion.</em></h2><p>Video hosted by Instagram. Playback may require Instagram access in some regions.</p></div><div class="video-frame"><iframe title="{esc(p['title'])} video" src="https://www.instagram.com/reel/{esc(p['embed'])}/embed/" loading="lazy" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe></div></section>''' if p.get('embed') else '')
    story = f'''<h2>The brief</h2><p>{esc(p['objective'])}</p><h2>Approach</h2><p>{esc(p['process'])}</p>''' if p.get('objective') else '''<h2>Explore the source</h2><p>This page introduces the practice and links to the source supplied by BIG MO. Original exports, exact credits, production process and outcomes can be added here once confirmed.</p>'''
    body=f'''<main id="main" class="detail"><div class="detail-back"><a href="/#work">← All work</a><span>{esc(p['kind'])} / {esc(p['category'])}</span></div><section class="detail-hero {p['tone']}"><span class="eyebrow">Selected practice / BIG MO</span><h1>{esc(p['title'])}<span>.</span></h1><p>{esc(p['summary'])}</p><div class="detail-graphic" aria-hidden="true"></div></section>{video}<section class="detail-content section-pad"><div><span class="eyebrow">At a glance</span><dl><div><dt>My contribution</dt><dd>{esc(p['role'])}</dd></div><div><dt>Format</dt><dd>{esc(p['format'])}</dd></div><div><dt>Current record</dt><dd>{esc(p['status'])}</dd></div></dl></div><div class="detail-story">{story}<a class="button button-dark" href="{esc(p['url'])}" target="_blank" rel="noopener noreferrer">{esc(p['linkLabel'])} ↗</a></div></section><section class="detail-next"><span class="eyebrow">Continue exploring</span><a href="/#work">See all work ↗</a></section></main>'''
    target=dist/'work'/p['slug']; target.mkdir(parents=True,exist_ok=True)
    (target/'index.html').write_text(shell(p['title'],p['summary'],body,f"work/{p['slug']}/"),encoding='utf-8')

(dist/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+origin+'/sitemap.xml\n',encoding='utf-8')
urls=['']+[f"work/{p['slug']}/" for p in projects]
(dist/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{origin}/{path}</loc></url>' for path in urls)+'</urlset>',encoding='utf-8')
docs = root / 'docs'
if docs.exists(): shutil.rmtree(docs)
shutil.copytree(dist, docs)
(docs/'.nojekyll').write_text('',encoding='utf-8')

# A flat export can be uploaded through GitHub's web file picker in one batch.
publish = root / 'publish'
if publish.exists(): shutil.rmtree(publish)
publish.mkdir()
for source in dist.rglob('*'):
    if not source.is_file(): continue
    relative = source.relative_to(dist)
    target = publish / (f'work-{relative.parts[1]}.html' if len(relative.parts) == 3 and relative.parts[0] == 'work' else source.name)
    if source.suffix in ('.html','.xml','.css','.js','.txt','.svg'):
        content = source.read_text(encoding='utf-8')
        if source.suffix in ('.html','.xml'):
            content = re.sub(r'/portfolio/work/([a-z0-9-]+)/',r'/portfolio/work-\1.html',content)
        target.write_text(content,encoding='utf-8')
    else:
        shutil.copy2(source,target)
(publish/'.nojekyll').write_text('',encoding='utf-8')





