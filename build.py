#!/usr/bin/env python3
"""Builds the Essential Nutrition site (static HTML) from content/*.json."""
import json, os, html as H
BASE = os.path.dirname(os.path.abspath(__file__)) + '/'
S = json.load(open(BASE + 'content/site.json', encoding='utf-8'))
SH = json.load(open(BASE + 'content/shakes.json', encoding='utf-8'))
e = lambda x: H.escape(str(x), quote=True)
STORE = S['store_url']; EMAIL = S['email']
LOC = S['locations']
CATS = SH['cats']
WCHOC = SH['white_choc']
n_flavors = sum(len(c['items']) for c in CATS) + 1


def photo(n, ext='jpg'):
    for x in (ext, 'png', 'jpg'):
        if os.path.exists(f'{BASE}photos/{n}.{x}'):
            return f'photos/{n}.{x}'
    return ''


NAV = [('index.html', 'Home'), ('menu.html', 'Menu'), ('products.html', 'Products'), ('coaches.html', 'Coaches'),
       ('results.html', 'Results'), ('locations.html', 'Locations'), ('contact.html', 'Contact'), ('join.html', 'Join the Team')]
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">')


def loc_cards(compact=False):
    out = ''
    for l in LOC:
        hrs = ''.join(f'<li><span>{e(d)}</span><b>{e(t)}</b></li>' for d, t in l['hours'])
        out += (f'<article class="loc" data-open=\'{e(json.dumps(l["open"]))}\'>'
                f'<div class="loc-top"><span class="pill open-pill" data-state="">Hours</span><h3>{e(l["name"])}</h3><p class="town">{e(l["town"])}</p></div>'
                f'<p class="addr">{e(l["addr"])}<br>{e(l["city"])}</p>'
                f'<ul class="hrs">{hrs}</ul>'
                f'<p class="loc-actions"><a class="btn btn-sm" href="tel:{l["phone"].replace("-", "")}">Call {e(l["phone"])}</a> '
                f'<a class="btn btn-sm btn-ghost" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query={e((l["addr"] + " " + l["city"]).replace(" ", "+"))}">Directions</a></p></article>')
    return out


def page(fname, title, desc, body, hero='', extra_head='', extra_foot=''):
    nav = ''.join(f'<a href="{h}"{" class=\"active\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0e1410">
<link rel="icon" href="photos/logo.png">
{FONTS}
<link rel="stylesheet" href="styles.css">
{extra_head}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <a class="brand" href="index.html"><img src="{photo('logo')}" alt="Essential Nutrition"></a>
  <nav id="nav" aria-label="Main">{nav}</nav>
  <a class="btn btn-sm order" href="{e(STORE)}" target="_blank" rel="noopener">Order Online</a>
  <button class="menu-btn" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
</header>
{hero}
<main id="main">{body}</main>
<footer class="site-footer">
  <div class="foot-top"><img src="{photo('logo')}" alt="Essential Nutrition" class="foot-logo"><p>{e(S['goal'])}</p>
  <a class="btn" href="{e(STORE)}" target="_blank" rel="noopener">Order Online</a></div>
  <div class="foot-locs">{''.join(f'<div><h4>{e(l["name"])}</h4><p>{e(l["addr"])}<br>{e(l["city"])}<br><a href="tel:{l["phone"].replace("-", "")}">{e(l["phone"])}</a></p></div>' for l in LOC)}</div>
  <p class="legal">&copy; 2026 Essential Nutrition &middot; <a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a><br>
  Independent Herbalife distributors. Herbalife&reg; names and product images belong to Herbalife. Individual results vary.</p>
</footer>
{extra_foot}
<script src="main.js"></script>
</body></html>"""


def write(f, h):
    open(BASE + f, 'w', encoding='utf-8').write(h)


def head(kicker, title, sub=''):
    return f'<div class="head"><p class="kicker">{e(kicker)}</p><h2>{title}</h2>{f"<p class=sub>{e(sub)}</p>" if sub else ""}</div>'


def sec(inner, cls=''):
    return f'<section class="section {cls}"><div class="wrap">{inner}</div></section>'


def phero(kicker, title, sub, img=''):
    st = f' style="--hero-img:url({img})"' if img else ''
    return (f'<section class="phero"{st}><div class="wrap"><p class="kicker">{e(kicker)}</p><h1>{title}</h1>'
            f'<p class="lead">{e(sub)}</p></div></section>')


# ---------- HOME ----------
flav_names = [i['name'] for c in CATS for i in c['items']]
hero = f"""<section class="hero"><div class="wrap hero-grid">
  <div class="hero-copy">
    <p class="kicker">Saint John &middot; Lowell &middot; Merrillville &middot; Cedar Lake</p>
    <h1>Shakes. Teas.<br><em>A coach in your corner.</em></h1>
    <p class="lead">Pick from {n_flavors} shake flavors, build a loaded tea, and get a plan that fits your goals, all in one stop.</p>
    <div class="actions"><a class="btn" href="menu.html">See the menu</a><a class="btn btn-ghost" href="{e(STORE)}" target="_blank" rel="noopener">Order online</a></div>
  </div>
  <div class="hero-art">
    <figure class="taped"><img class="hero-photo" src="{photo('hero-shakes')}" alt="Fresh fruit shakes"></figure>
    <p class="note">{n_flavors} flavors,<br>and counting &rarr;</p>
  </div></div></section>"""

av = ''.join(f'<img src="{photo(c["p"])}" alt="" loading="lazy">' for c in S['coaches'] if c['p'])[:0]
coach_av = ''.join(f'<img src="{photo(c["p"])}" alt="Coach {e(c["n"])}" loading="lazy">' for c in S['coaches'][:6] if c['p'])
paths = f"""<div class="paths">
  <a class="path" href="menu.html"><span class="pimg" style="background-image:url({photo('tea-tropical')})"></span><span class="pbody"><b>The Menu</b><em>{n_flavors} shake flavors, specialty teas, add-ins and oatmeal bowls.</em><span class="go">Browse flavors &rarr;</span></span></a>
  <a class="path" href="coaches.html"><span class="pimg avs">{coach_av}</span><span class="pbody"><b>Meet the Coaches</b><em>{len(S['coaches'])} coaches with their own stories, ready to build your plan.</em><span class="go">Pick your coach &rarr;</span></span></a>
  <a class="path" href="results.html"><span class="pimg" style="background-image:url({photo('r-judy')});background-position:center 30%"></span><span class="pbody"><b>Real Results</b><em>Challenge stories and before &amp; after photos from our customers.</em><span class="go">See the stories &rarr;</span></span></a>
</div>"""
home = sec(head('Start here', 'Find your fit') + paths)

steps = f"""<div class="steps">
  <div class="step"><span class="num">1</span><h3>Start with aloe</h3><p class="chips">{''.join(f'<span>{e(x)}</span>' for x in S['aloe'])}</p><p>{e(S['aloe_note'])}</p></div>
  <div class="step"><span class="num">2</span><h3>Add your tea</h3><p class="chips">{''.join(f'<span>{e(x)}</span>' for x in S['tea_base'][:5])}<span>+3 more</span></p><p>{e(S['tea_note'])}</p></div>
  <div class="step"><span class="num">3</span><h3>Pick your add-ins</h3><p class="chips">{''.join(f'<span>{e(x)}</span>' for x in S['addins'][0][1] + S['addins'][1][1][:2])}</p><p>Boost any shake or tea with protein, fruit, fiber and more.</p></div>
</div>"""
home += sec(head('Build your drink', 'Three steps to <em>your</em> perfect cup') + steps +
            '<p class="center"><a class="btn" href="menu.html#specialty">See specialty teas &amp; add-ins</a></p>', 'dark')

cats = ''.join(f'<a class="catcard c{i}" href="menu.html#shakes"><b>{e(c["name"])}</b><span>{len(c["items"])} flavors</span><em>{e(", ".join(x["name"] for x in c["items"][:3]))}&hellip;</em></a>' for i, c in enumerate(CATS))
home += sec(head('The flavor list', 'Over a hundred ways to say <em>shake</em>', f'Each one has {S["shake_stats"][1][1]} of protein and 24+ essential vitamins and minerals.')
            + f'<div class="catcards">{cats}</div><p class="center"><a class="btn" href="menu.html#shakes">Explore every flavor</a></p>')
home = home.replace('Over a hundred ways to say', 'Nearly a hundred ways to say') if n_flavors < 100 else home

home += sec(head('Come in', 'Four spots in Northwest Indiana') + f'<div class="locs">{loc_cards()}</div>', 'tint')
write('index.html', page('index.html', 'Essential Nutrition | Shakes, Teas & Coaching in Northwest Indiana',
      'Shakes, teas and coaching at four locations in Saint John, Lowell, Merrillville and Cedar Lake, Indiana.', home, hero))

# ---------- MENU ----------
chips = ''.join(f'<button class="chip" data-cat="{i}">{e(c["name"])}</button>' for i, c in enumerate(CATS))
bar = f"""<div class="filters" id="filters">
  <input id="q" type="search" placeholder="Search {n_flavors} flavors&hellip;" aria-label="Search flavors">
  <div class="chipbar"><button class="chip on" data-cat="all">All</button>{chips}
  <label class="tog"><input type="checkbox" id="postOnly"> <span>&#9733; Post-workout</span></label>
  <label class="tog"><input type="checkbox" id="nopb"> <span>No peanut butter</span></label></div></div>"""
cols = ''
for i, c in enumerate(CATS):
    lis = ''.join(f'<li data-name="{e(x["name"].lower())}" data-pb="{int(x["pb"])}" data-post="{int(x["post"])}">'
                  f'<span class="nm">{e(x["name"])}</span>{"<i class=tag-post title=Post-workout>&#9733;</i>" if x["post"] else ""}{"<i class=tag-pb>PB</i>" if x["pb"] else ""}</li>'
                  for x in c['items'])
    if i == 2:
        sub = ', '.join(WCHOC)
        lis += f'<li data-name="white chocolate {e(sub.lower())}" data-pb="1" data-post="0"><span class="nm">White Chocolate</span><i class="tag-pb">PB</i><small>choice of {e(sub)}</small></li>'
    cols += f'<div class="flcol col{i}" data-cat="{i}"><h3>{e(c["name"])} <span class="count">{len(c["items"]) + (1 if i == 2 else 0)}</span></h3><ul>{lis}</ul></div>'
stats = ''.join(f'<li><span>{e(k)}</span><b>{e(v)}</b></li>' for k, v in S['shake_stats'])
menu = sec(f'<div id="shakes">{head("Shake flavors", "Pick your <em>flavor</em>", "Every flavor comes with 24+ essential vitamins and minerals.")}'
           f'<div class="nfacts"><h4>Shake Facts</h4><p>Every flavor, 24+ essential vitamins &amp; minerals</p><ul>{stats}</ul></div><p class="legend"><i class="tag-post">&#9733;</i> can be made into a post-workout shake &nbsp; <i class="tag-pb">PB</i> contains peanut butter</p>{bar}'
           f'<div class="flcols">{cols}</div><p class="none" id="none" hidden>No flavors match. Try a different search.</p></div>')

st = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in S['specialty_teas'])
gg = ''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in S['gargantuan'])
spec = f'<div id="specialty">{head("Specialty drinks", "Teas with <em>personality</em>", S["tea_sizes"])}'
spec += f'<div class="two"><div class="panel"><h3>Specialty teas</h3><ul class="menu-list">{st}</ul></div><div class="panel"><h3>Gargantuan teas</h3><p class="small">32 oz only</p><ul class="menu-list">{gg}</ul><img class="rounded" src="{photo("tea-tropical")}" alt="Tropical tea" loading="lazy"></div></div></div>'
menu += sec(spec, 'tint')

coffee = f"""<div class="two center-v"><div><p class="kicker">Iced coffee</p><h2>Coffee, <em>upgraded</em></h2><p>{e(S['coffee_text'])}</p>
<p><b>Original flavors:</b> {e(', '.join(S['coffee_orig']))}</p><p><b>Almost any shake flavor works. We recommend:</b></p>
<p class="chips big">{''.join(f'<span>{e(x)}</span>' for x in S['coffee_rec'])}</p></div><img class="rounded" src="{photo('iced')}" alt="Iced coffee" loading="lazy"></div>"""
menu += sec(coffee)

ai = ''.join(f'<div class="addin"><h4>{e(g)}</h4><p>{" · ".join(e(x) for x in v)}</p></div>' for g, v in S['addins'])
menu += sec(head('Add-ins', 'Upgrade any <em>shake or tea</em>', 'Add-ins can enhance the tea or shake of your choice.') + f'<div class="addins">{ai}</div>', 'dark')

bw = ''.join(f'<span>{e(x)}</span>' for x in S['bowls'])
menu += sec(f'<div class="two center-v"><img class="rounded" src="{photo("oats")}" alt="Oatmeal bowl" loading="lazy"><div><p class="kicker">Breakfast</p><h2>Oatmeal <em>bowls</em></h2><p>{e(S["bowl_text"])}</p><p><b>Almost any shake flavor can be made into a bowl. We recommend:</b></p><p class="chips big">{bw}</p></div></div>')
menu += sec(f'<p class="center cta-line">Ready to order? <a class="btn" href="{e(STORE)}" target="_blank" rel="noopener">Order Online</a> <a class="btn btn-ghost-dark" href="locations.html">Find a location</a></p>', 'tint')
write('menu.html', page('menu.html', 'Menu | Essential Nutrition', f'{n_flavors} shake flavors, specialty teas, add-ins, iced coffee and oatmeal bowls.', menu,
      phero('The menu', 'Shakes, teas &amp; <em>more</em>', 'Search the full flavor list, filter by post-workout or peanut-free, and build your own drink.')))


# ---------- PRODUCTS ----------
def prod_grid(items, cls=''):
    out = ''
    for n, p, l in items:
        img = f'<img src="{photo(p)}" alt="{e(n)}" loading="lazy">' if p and photo(p) else f'<span class="noimg">{e(n[0])}</span>'
        out += f'<a class="prod {cls}" href="{e(l)}" target="_blank" rel="noopener"><span class="pimgbox">{img}</span><b>{e(n)}</b><span class="buy">Order &rarr;</span></a>'
    return f'<div class="prods">{out}</div>'


ms = S['meal_shakes']
bl = ''.join(f'<li>{e(b)}</li>' for b in ms['bullets'])
prod = sec(head('Meal replacement', 'Protein <em>meal shakes</em>') + f'<div class="panel wide"><h3>{e(ms["title"])}</h3><p class="small">Key benefits</p><ul class="ticks">{bl}</ul></div>{prod_grid(ms["items"], "sm")}')
prod += sec(head('Boost it', 'Protein powder <em>boosters</em>') + prod_grid(S['boosters']), 'tint')
prod += sec(head('Hot or iced', 'Herbal <em>teas</em>') + prod_grid(S['teas']))
prod += sec(head('Weight loss', 'Weight loss <em>enhancers</em>', 'Ask a coach which products fit your plan.') + prod_grid(S['weightloss']), 'tint')
prod += sec(f'<p class="center cta-line">Not sure where to start? <a class="btn" href="coaches.html">Talk to a coach</a></p>')
write('products.html', page('products.html', 'Products | Essential Nutrition', 'Herbalife protein meal shakes, boosters, herbal teas and weight loss enhancers.', prod,
      phero('Products', 'The <em>products</em>', 'Meal shakes, protein boosters, herbal teas and weight loss enhancers. Tap any product to order.')))

# ---------- COACHES ----------
cards = ''
for c in S['coaches']:
    img = f'<img src="{photo(c["p"])}" alt="Coach {e(c["n"])}" loading="lazy">' if c['p'] else f'<span class="noimg big">{e(c["n"][0])}</span>'
    first = c['t'].split('. ')[0].rstrip('.') + '.'
    first = first if len(first) < 170 else c['t'][:150].rsplit(' ', 1)[0] + '…'
    cards += (f'<article class="coach"><div class="cimg">{img}</div><div class="cbody"><p class="kicker">Coach</p><h3>{e(c["n"])}</h3>'
              f'<p class="teaser">{e(first)}</p><details><summary>Read {e(c["n"])}&rsquo;s story</summary><p>{e(c["t"])}</p></details>'
              f'<a class="btn btn-sm" href="{e(c["l"])}" target="_blank" rel="noopener">Shop with {e(c["n"])}</a></div></article>')
co = sec(f'<div class="coaches">{cards}</div>')
write('coaches.html', page('coaches.html', 'Coaches | Essential Nutrition', 'Meet the Essential Nutrition coaches and pick the one that fits you.', co,
      phero('Pick your coach', 'Meet the <em>coaches</em>', 'Every coach has a story. Read a few, pick the one who sounds like you, and shop through their page.')))

# ---------- RESULTS ----------
def rcard(r, cls=''):
    li = ''.join(f'<li>{e(x)}</li>' for x in r['s'])
    return (f'<article class="rcard {cls}"><div class="rimg"><img src="{photo(r["p"])}" alt="{e(r["n"])}" loading="lazy"></div>'
            f'<div class="rbody"><span class="pill">{e(r["tag"])}</span><h3>{e(r["n"])}</h3><ul class="ticks">{li}</ul></div></article>')


res = sec(head('Customer stories', 'Challenge <em>results</em>', 'Here at Essential Nutrition, we’re happy to provide personalized, wholistic health plans.') +
          f'<div class="rgrid">{"".join(rcard(r) for r in S["results"])}</div>')
res += sec(head('Before & after', 'Two weeks <em>in</em>') + f'<div class="rgrid three">{"".join(rcard(r, "wide") for r in S["before_after"])}</div>', 'tint')
res += sec('<p class="disclaimer">Results shown are from individual customers and are not typical. Individual results vary and depend on many factors, including diet, activity and consistency. Talk with your healthcare provider before starting any nutrition or weight management program.</p>'
           f'<p class="center cta-line">Ready to write your own story? <a class="btn" href="coaches.html">Pick a coach</a></p>')
write('results.html', page('results.html', 'Results | Essential Nutrition', 'Real customer challenge results and before and after photos.', res,
      phero('Results', 'Real people. <em>Real results.</em>', 'Challenge stories and before & after photos from Essential Nutrition customers.')))

# ---------- LOCATIONS (list on the left, Google map on the right) ----------
def gq(l):
    return (l['addr'] + ', ' + l['city']).replace(' ', '+')


def loc_pick():
    out = ''
    for i, l in enumerate(LOC):
        hrs = ''.join(f'<li><span>{e(d)}</span><b>{e(t)}</b></li>' for d, t in l['hours'])
        out += (f'<article class="loc pick{" on" if i == 0 else ""}" tabindex="0" role="button" aria-label="Show {e(l["name"])} on the map" '
                f'data-q="{e(gq(l))}" data-name="{e(l["name"])}" data-open=\'{e(json.dumps(l["open"]))}\'>'
                f'<div class="loc-top"><span class="pill open-pill" data-state="">Hours</span><h3>{e(l["name"])}</h3></div>'
                f'<p class="addr">{e(l["addr"])}, {e(l["city"])}</p><ul class="hrs">{hrs}</ul>'
                f'<p class="loc-actions"><a class="btn btn-sm" href="tel:{l["phone"].replace("-", "")}">Call {e(l["phone"])}</a> '
                f'<a class="btn btn-sm btn-ghost" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query={e(gq(l))}">Directions</a></p></article>')
    return out


split = (f'<div class="locsplit"><div class="locside">{loc_pick()}</div>'
         f'<div class="mapwrap"><iframe id="gmap" class="map" title="Map to {e(LOC[0]["name"])}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" '
         f'src="https://www.google.com/maps?q={gq(LOC[0])}&amp;output=embed"></iframe>'
         f'<p class="small">Choose a location on the left to see it on the map. Drag and zoom to look around.</p></div></div>')
loc = sec(head('Find us', 'Our <em>four locations</em>') + split)
write('locations.html', page('locations.html', 'Locations | Essential Nutrition', 'Hours, addresses, phone numbers and a map for our Saint John, Lowell, Merrillville and Cedar Lake locations.', loc,
      phero('Locations', 'Four shops, <em>one team</em>', 'Pick a location to see its hours and find it on the map.')))

# ---------- CONTACT ----------
opts = ''.join(f'<option>{e(l["name"])} ({e(l["town"])})</option>' for l in LOC)
form = f"""<form class="contact" name="contact" method="POST" action="thanks.html" data-netlify="true" netlify-honeypot="bot-field">
<input type="hidden" name="form-name" value="contact"><p hidden><label>Don’t fill this out: <input name="bot-field"></label></p>
<h3>Ask us a question</h3>
<label>Your name<input name="name" required autocomplete="name"></label>
<label>Email<input type="email" name="email" required autocomplete="email"></label>
<label>Phone (optional)<input type="tel" name="phone" autocomplete="tel"></label>
<label>Which location is closest to you?<select name="location"><option value="">Not sure</option>{opts}</select></label>
<label>Your question<textarea name="message" rows="6" required></textarea></label>
<button class="btn" type="submit">Send message</button></form>"""
phones = ''.join(f'<li><span>{e(l["town"])}</span><a href="tel:{l["phone"].replace("-", "")}">{e(l["phone"])}</a></li>' for l in LOC)
side = (f'<div class="panel"><h3>Prefer to call or email?</h3><p>Questions about shakes, teas, coaching or the products? We’re happy to help.</p>'
        f'<p><b>Email</b><br><a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a></p><p><b>Call a location</b></p><ul class="phones">{phones}</ul>'
        f'<p class="small">Hours and addresses are on the <a href="locations.html">Locations</a> page.</p></div>')
write('contact.html', page('contact.html', 'Contact | Essential Nutrition', 'Ask Essential Nutrition a question about shakes, teas, coaching or business opportunities.',
      sec(f'<div class="two contact-grid">{form}{side}</div>'),
      phero('Contact', 'Got a <em>question?</em>', 'Send us a message and we’ll get back to you, or call the location nearest you.')))
write('thanks.html', page('thanks.html', 'Thank you | Essential Nutrition', 'Thanks for your message.',
      sec('<div class="center"><h2>Thank you!</h2><p class="lead2">We got your message and will get back to you soon.</p><p><a class="btn" href="index.html">Back to the home page</a></p></div>')))

# ---------- JOIN ----------
bt = ''.join(f'<p>{e(t)}</p>' for t in S['biz_text'])
join = sec(f'<div class="two center-v"><div>{bt}<p><b>To learn more about our member distribution opportunity,</b> call us at <a href="tel:2195580111">219-558-0111</a> or email <a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>.</p></div>'
           f'<div class="panel"><h3>Get involved</h3><ul class="ticks"><li>Supply great-tasting nutrition to people in your community</li><li>Work alongside our coaches</li><li>Meal replacement shakes and supplements your clients will love</li></ul><a class="btn" href="contact.html">Contact us</a></div></div>'
           f'<p class="disclaimer">{e(S["biz_disclaimer"])}</p>')
write('join.html', page('join.html', 'Join the Team | Essential Nutrition', 'Business opportunities with Essential Nutrition.', join,
      phero('Business opportunities', 'Spread the <em>word</em>', 'Once you try our products, you might want to share them. Here is how.')))
print('Built 9 pages.')
