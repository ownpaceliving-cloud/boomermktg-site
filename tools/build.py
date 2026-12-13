import os, sys
ROOT = sys.argv[1]
NAV = [("Home","index.html"),("Services","services.html"),("Clipping","clipping.html"),("Blog","blog/index.html"),("Clip Studio","clip-studio/"),("Zoomer","zoomer/index.html")]
ZNAV = [("Zoomer Home","zoomer/index.html"),("Pricing","zoomer/index.html#pricing"),("Analytics & Legal","zoomer/index.html#rules"),("Blog","zoomer/blog/index.html"),("Boomer Marketing","index.html")]
BRANDS = {
 "boomer": dict(nav=NAV, logo='Boomer <span>Marketing</span>', home="index.html", cta=("Get Started","services.html#contact"), cls="",
   foot='<strong>Boomer Marketing</strong><span>Marketing for the 55+ customer · <a href="{pre}blog/index.html">Insights</a> · <a href="{pre}zoomer/index.html">Zoomer Marketing (18-34)</a> · <a href="{pre}services.html#contact">Contact</a></span><span>© 2026 Boomer Marketing</span>'),
 "zoomer": dict(nav=ZNAV, logo='Zoomer <span>Marketing</span>', home="zoomer/index.html", cta=("Talk to us","zoomer/index.html#start"), cls=' class="zoomer"',
   foot='<strong>Zoomer Marketing</strong><span>Marketing to 18-34, a Boomer Marketing service · <a href="{pre}zoomer/blog/index.html">Blog</a> · A <a href="{pre}index.html">Boomer Marketing</a> studio</span><span>© 2026 Boomer Marketing</span>'),
}
def page(path, title, desc, body, active, noindex=False, brand="boomer"):
    B = BRANDS[brand]
    depth = path.count("/")
    pre = "../" * depth
    links = "".join(f'<a href="{pre}{h}"{" aria-current=\"page\"" if t==active else ""}>{t}</a>' for t,h in B["nav"])
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="https://boomermktg.com/{path.replace('index.html','')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/site.css">
</head>
<body{B["cls"]}>
<header><div class="wrap nav"><a class="logo" href="{pre}{B["home"]}">{B["logo"]}</a><nav class="navlinks">{links}<a class="btn" href="{pre}{B["cta"][1]}">{B["cta"][0]}</a></nav></div></header>
<main>
{body}
</main>
<footer><div class="wrap footer-row">{B["foot"].format(pre=pre)}</div></footer>
<script src="{pre}assets/forms.js"></script>
</body>
</html>
'''
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    open(full, "w").write(html)

ART = "blog/boomers-short-form-video.html"

page("index.html", "Boomer Marketing | Marketing for the 55+ customer",
 "Ads, short-form clips and content built for people 55 and older, the customers with the most spending power and the least attention from marketers.",
f'''<section class="hero"><div class="wrap hero-grid"><div>
<div class="eyebrow">Marketing for the 55+ customer</div>
<h1>The richest audience online is the one most brands forget.</h1>
<p class="lead">Boomer Marketing builds ads, short-form video and content for people 55 and older. They're on YouTube and Facebook every day, they hold the spending power, and almost nobody is talking to them well.</p>
<div class="actions"><a class="btn" href="services.html#contact">Talk to us</a><a class="btn alt" href="{ART}">Why 55+ matters</a></div>
</div><div class="photo"><img src="assets/img/insights-desk.jpg" alt="Marketing plans, consumer insight reports and a laptop on a desk" width="1024" height="1024"></div></div></section>

<section><div class="wrap"><div class="section-head"><div class="eyebrow">What we do</div><h2>Three ways we help</h2><p class="lead">Everything we make is written, cut and tested for viewers 55 and up. That's the whole point.</p></div>
<div class="cards">
<article class="card"><div class="icon">🎯</div><h3>55+ Ads</h3><p>Facebook, Instagram and YouTube ads with the pacing, type size and tone that older buyers respond to. We build them to turn clicks into buyers, not just cheap clicks.</p><a class="more" href="services.html">See ad services</a></article>
<article class="card"><div class="icon">🎬</div><h3>Short-Form Clipping</h3><p>Send us your long videos. We turn them into ready-to-post vertical clips with hooks, word-by-word captions, punch-in zooms and music.</p><a class="more" href="clipping.html">See clipping</a></article>
<article class="card"><div class="icon">✍️</div><h3>Content &amp; Strategy</h3><p>Blogs, guides and email that answer what 55+ customers actually search for, so your brand shows up on Google and in AI answers.</p><a class="more" href="services.html">See content services</a></article>
</div></div></section>

<section class="cream"><div class="wrap"><div class="section-head"><div class="eyebrow">Why 55+</div><h2>The numbers most marketers skip</h2></div>
<div class="stats">
<div class="stat"><b>$12.5T</b><span>in U.S. economic activity from Americans 50 and older in 2024</span><small>AARP Longevity Economy Outlook, via Axios</small></div>
<div class="stat"><b>9 in 10</b><span>adults 50+ use social media, and 8 in 10 stream video every week</span><small>AARP 2026 Tech Trends</small></div>
<div class="stat"><b>46% vs 15%</b><span>share of U.S. adults over 50, versus their share of online images in AARP's 2019 study</span><small>AARP, via CBS News</small></div>
<div class="stat"><b>90%</b><span>of adults 50+ own a smartphone, up from 55% in 2016</span><small>AARP 2026 Tech Trends</small></div>
</div>
<p style="text-align:center;margin-top:28px"><a class="btn" href="{ART}">Read the full breakdown</a></p>
</div></section>

<section><div class="wrap split"><div>
<div class="eyebrow">How we work</div><h2>We practice on our own brand first</h2>
<p class="lead">We run our own store for older adults, Own Pace Living. Every ad style, caption size and posting rhythm we sell gets tried there first, with our own money. When we share a number, it's a real one, and we'll tell you where it came from.</p>
<ul class="checks"><li>Plain words and big, readable captions</li><li>Hooks that respect the viewer instead of shouting</li><li>Small test budgets and clear stop rules before anything scales</li></ul>
</div><div class="photo"><img src="assets/img/strategy-desk.jpg" alt="Brand strategy books, a marketing report and a laptop on a desk" width="1024" height="1024"></div></div></section>

<section class="band"><div class="wrap" style="text-align:center">
<h2>Get our 55+ marketing notes</h2><p class="lead" style="margin:0 auto">One short email when we publish something useful about reaching older customers. No spam.</p>
<form class="signup" data-list="newsletter"><input type="email" name="email" placeholder="Your email address" aria-label="Email address" required><button class="btn" type="submit">Subscribe</button></form><p class="form-msg"></p>
</div></section>''', "Home")

page("services.html", "Services | Boomer Marketing",
 "55+ ads, short-form clipping and content strategy for brands that want to reach older customers.",
'''<section class="hero" style="padding:64px 0"><div class="wrap" style="text-align:center"><div class="eyebrow">Services</div><h1>Marketing built for 55+ customers</h1><p class="lead" style="margin:0 auto">Pick what you need below and send us a note. We reply by email, usually within a day.</p></div></section>
<section><div class="wrap"><div class="cards">
<article class="card"><img src="assets/img/service-performance.svg" alt="" style="height:120px;margin-bottom:14px"><h3>55+ Ads</h3><p>Meta and YouTube campaigns for products older adults buy. We write the ads, make the creative, set small test budgets with stop rules, and report what's working in plain English.</p><a class="btn" href="#contact" data-service="55+ Ads">Inquire</a></article>
<article class="card"><img src="assets/img/service-brand-growth.svg" alt="" style="height:120px;margin-bottom:14px"><h3>Short-Form Clipping</h3><p>Long videos turned into vertical clips for Shorts, Reels and TikTok: hook title, word-by-word captions, zooms and licensed music. Titles and post captions included.</p><a class="btn" href="clipping.html">How clipping works</a></article>
<article class="card"><img src="assets/img/service-strategy.svg" alt="" style="height:120px;margin-bottom:14px"><h3>Content &amp; Strategy</h3><p>Sourced blog posts, buying guides and emails written for 55+ readers, plus a simple plan for what to publish and when.</p><a class="btn" href="#contact" data-service="Content">Inquire</a></article>
</div></div></section>
<section id="contact" class="cream"><div class="wrap"><div class="section-head"><h2>Get in touch</h2><p class="lead">Tell us a little about your brand and what you want to try first.</p></div>
<form class="form-box" data-list="inquiry"><div class="form-grid">
<label class="field">Name<input type="text" name="name" required></label>
<label class="field">Email<input type="email" name="email" required></label>
<label class="field full">Service<select name="service"><option>55+ Ads</option><option>Short-Form Clipping</option><option>Content &amp; Strategy</option><option>Not sure yet</option></select></label>
<label class="field full">Website or channel<input type="text" name="website" placeholder="https://"></label>
<label class="field full">What can we help with?<textarea name="message"></textarea></label>
</div><button class="btn" type="submit" style="margin-top:18px">Send inquiry</button><p class="form-msg"></p></form></div></section>''', "Services")

page("clipping.html", "Short-Form Clipping Service | Boomer Marketing",
 "We turn your long videos into ready-to-post vertical clips with hooks, word-by-word captions, zooms and music, including clips built for the fast-growing 55+ audience.",
f'''<section class="hero"><div class="wrap hero-grid"><div>
<div class="eyebrow">Short-form clipping</div>
<h1>Your long videos, cut into clips people finish.</h1>
<p class="lead">Send us a podcast, livestream or long video. We send back vertical clips for YouTube Shorts, Reels and TikTok, ready to post, with titles and captions written for you.</p>
<div class="actions"><a class="btn" href="services.html#contact">Get clips made</a><a class="btn alt" href="{ART}">Why older viewers matter</a></div>
</div><div class="photo"><img src="assets/img/insights-desk.jpg" alt="Consumer insight reports, market trends and a laptop on a desk" width="1024" height="1024"></div></div></section>

<section><div class="wrap"><div class="section-head"><h2>How it works</h2></div>
<ol class="steps">
<li><b>Send your video</b>Share a link or file you own the rights to. Tell us your audience and goals.</li>
<li><b>We find the moments</b>We read the full transcript and pick the strongest 30 to 60 second takes: a hook up front, one clear idea, a finished thought.</li>
<li><b>We edit</b>Vertical framing, word-by-word captions, a hook title, punch-in zooms and licensed background music that drops under your voice.</li>
<li><b>You post</b>You get the MP4s plus a title, caption and hashtags for each one.</li>
</ol></div></section>

<section class="cream"><div class="wrap split"><div>
<h2>What you get</h2>
<ul class="checks">
<li>Ready-to-post 9:16 clips in MP4</li>
<li>Bold, readable captions, sized for small screens and older eyes</li>
<li>A hook title on every clip, so the first two seconds do their job</li>
<li>Licensed music only, so your posts don't get muted or claimed</li>
<li>Titles, captions and hashtags for each clip</li>
</ul></div><div>
<h2>The audience others skip</h2>
<p class="lead">Most clips are edited for young viewers. But adults 50+ are now heavy video viewers: 8 in 10 stream video every week, according to AARP. We edit with them in mind too: clearer captions, calmer pacing and hooks that respect the viewer.</p>
<p><a class="btn" href="{ART}">Read: boomers and short-form video</a></p>
</div></div></section>

<section class="band"><div class="wrap" style="text-align:center"><h2>Try it on one video</h2><p class="lead" style="margin:0 auto 24px">Tell us about your channel and we'll suggest a first batch.</p><a class="btn" href="services.html#contact">Start with one video</a></div></section>''', "Clipping")

page("blog/index.html", "Insights | Boomer Marketing",
 "Sourced, practical notes on marketing to people 55 and older: ads, short-form video and content.",
f'''<section class="hero" style="padding:64px 0"><div class="wrap" style="text-align:center"><div class="eyebrow">Insights</div><h1>Marketing to 55+, without the guesswork</h1><p class="lead" style="margin:0 auto">Practical notes on reaching older customers. Every number links to where it came from.</p></div></section>
<section><div class="wrap">
<a class="post-card" href="make-money-with-ai-build-in-public.html"><img src="../assets/img/build/opl-home.jpg" alt="" style="max-height:340px;width:100%;object-fit:cover"><div><div class="eyebrow">Build in public · AI</div><h2 style="font-size:34px">How we're using AI to build two businesses from $0, in public</h2><p class="lead">Two live businesses in five days, $0 on ads, $0 in sales so far. Every step, free tool and prompt, with the real numbers.</p><span class="more" style="font-weight:700">Read the build log →</span></div></a>
<a class="post-card" href="where-55-plus-spend-their-money.html"><img src="../assets/img/strategy-desk.jpg" alt="" style="max-height:340px;width:100%;object-fit:cover"><div><div class="eyebrow">Spending · Data</div><h2 style="font-size:34px">Where people over 55 actually spend their money</h2><p class="lead">2025 government data on what 55-64 and 65+ households spend, and the categories most brands miss.</p><span class="more" style="font-weight:700">Read the article →</span></div></a>
<a class="post-card" href="how-boomers-shop-for-gifts.html"><img src="../assets/img/insights-desk.jpg" alt="" style="max-height:340px;width:100%;object-fit:cover"><div><div class="eyebrow">Shopping habits · Gifts</div><h2 style="font-size:34px">How boomers shop for gifts, and what actually makes them buy</h2><p class="lead">Reviews beat influencers, but social ads still move them. A sourced playbook for 55+ gift buyers.</p><span class="more" style="font-weight:700">Read the article →</span></div></a>
<a class="post-card" href="boomers-short-form-video.html"><img src="../assets/img/insights-desk.jpg" alt="" style="max-height:340px;width:100%;object-fit:cover"><div><div class="eyebrow">Short-form video · Ads</div><h2 style="font-size:34px">Boomers are watching short videos now. Most brands haven't noticed.</h2><p class="lead">Older adults stream video every week and hold most of the spending power. Here's what that means for your ads and your clips.</p><span class="more" style="font-weight:700">Read the article →</span></div></a>
</div></section>''', "Blog")
print("built")

SRC = [
 ("pew", "Americans' Social Media Use 2025", "Pew Research Center", "https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/", "YouTube and Facebook are the only sites asked about that a majority in all age groups use"),
 ("pew-tiktok", "Americans' Social Media Use 2025 (daily TikTok use)", "Pew Research Center", "https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/", "compared with just 5% of adults ages 65 and older"),
 ("aarp-tech", "2026 Tech Trends and Adults 50-Plus", "AARP Research", "https://www.aarp.org/pri/topics/technology/internet-media-devices/2026-technology-trends-older-adults/", "Nine in 10 use social media, and 8 in 10 stream video weekly."),
 ("aarp-phone", "2026 Tech Trends and Adults 50-Plus (smartphones)", "AARP Research", "https://www.aarp.org/pri/topics/technology/internet-media-devices/2026-technology-trends-older-adults/", "smartphone ownership soared from 55% in 2016 to 90% in 2025"),
 ("aarp-spend", "2026 Tech Trends and Adults 50-Plus (tech spending)", "AARP Research", "https://www.aarp.org/pri/topics/technology/internet-media-devices/2026-technology-trends-older-adults/", "On average older adults spent $756 on technology."),
 ("civic", "TikTok adoption skyrockets among older consumers", "EMARKETER, citing CivicScience", "https://www.emarketer.com/content/tiktok-adoption-skyrockets-among-older-consumers--proving-their-enduring-buying-power", "adoption for users 45+ growing 1,200% between 2019 and 2025, per CivicScience"),
 ("axios", "Gray matters (AARP Longevity Economy Outlook)", "Axios", "https://www.axios.com/2026/06/02/seniors-boomers-aarp-economy", "Americans age 50 and older generated $12.5 trillion in economic activity in the U.S. in 2024"),
 ("cbs", "Older Americans are half the country but seldom seen in online ads (AARP study)", "CBS News", "https://www.cbsnews.com/news/older-americans-are-half-the-country-but-seldom-seen-in-online-ads", "Although 46% of the U.S. adult population is over 50, only 15% of the images"),
 ("loomer", "Age and Gender targeting", "Jon Loomer Digital (Meta ads practitioner)", "https://www.jonloomer.com/targeting-2/", "Meta knows I can get some unusually cheap leads from that age group."),
]
IDX = {k: i+1 for i,(k,*_) in enumerate(SRC)}
def c(k): return f'<sup><a href="#src-{k}">[{IDX[k]}]</a></sup>'
srcs = "".join(f'<li id="src-{k}"><a href="{u}" rel="noopener">{t}</a>, {p}. Quote: “{q}” <em>Checked Dec 13, 2026.</em></li>' for k,t,p,u,q in SRC)
art = f'''<section><article class="wrap article">
<div class="eyebrow">Short-form video · Ads</div>
<h1>Boomers are watching short videos now. Most brands haven't noticed.</h1>
<p class="meta">By Boomer Marketing · December 13, 2026 · 6 minute read</p>
<div class="quick"><b>Quick answer:</b> Adults over 50 are already heavy video viewers. Eight in 10 stream video every week{c("aarp-tech")}, and YouTube and Facebook reach a majority of every age group{c("pew")}. They also drive trillions in spending{c("axios")}. Yet most ads and clips are made for 25-year-olds. That gap is the opportunity.</div>

<h2>They're already on the apps</h2>
<p>The old picture of older adults offline is out of date. Nine in 10 adults 50 and older use social media{c("aarp-tech")}. Smartphone ownership in that group went from 55% in 2016 to 90% in 2025{c("aarp-phone")}.</p>
<p>YouTube and Facebook stand out. Pew found they're the only big sites used by a majority of every age group it asked about{c("pew")}. Both now push short vertical video hard, through Shorts and Reels. So the short-form feed is where a lot of older viewers already spend their time.</p>

<h2>Short-form is growing fast with older viewers</h2>
<p>TikTok is the clearest example. CivicScience found TikTok adoption among people 45 and older grew 1,200% from 2019 to 2025{c("civic")}.</p>
<p>It's still early, though. Only 5% of adults 65 and older use TikTok every day{c("pew-tiktok")}. To us, that's the interesting part. The audience is arriving, and very few creators or brands are making clips with them in mind yet.</p>

<h2>They hold the spending power</h2>
<p>Americans 50 and older generated $12.5 trillion in U.S. economic activity in 2024{c("axios")}. That's not a niche. It's one of the biggest customer groups in the country.</p>
<p>They also buy the things ads sell. In AARP's survey, adults 50+ spent $756 on technology on average{c("aarp-spend")}.</p>

<h2>So why do ads ignore them?</h2>
<p>In a 2019 AARP study, 46% of U.S. adults were over 50, but they showed up in only 15% of the online images studied{c("cbs")}. A lot of marketing still looks and sounds like it was made for someone in their twenties.</p>
<p>That leaves a lot of room. When almost nobody is speaking to a group of buyers, the brand that does it well stands out quickly.</p>

<h2>Is it expensive to target boomers?</h2>
<p>Here's the honest answer: the clicks are often not the expensive part. One well-known Meta ads expert put it plainly: “Meta knows I can get some unusually cheap leads from that age group.”{c("loomer")} He also warns those cheap leads can be low quality.</p>
<p>That's the real cost. Cheap clicks from older viewers are easy to buy. Buyers are harder. Ads made for younger people waste the click: tiny captions, fast cuts, slang and hooks that feel like a trick. The money goes to people who tap and then leave.</p>
<p>Here is what we build for older viewers instead:</p>
<ul>
<li>Big, high-contrast captions, so the words land even with the sound off.</li>
<li>One clear idea per clip, said in the first two seconds.</li>
<li>Calm pacing that respects the viewer instead of shouting.</li>
<li>Real product shots instead of stock photos of smiling models.</li>
<li>Small test budgets with a stop rule, before anything scales.</li>
</ul>

<h2>What this means for you</h2>
<p>If you sell something older adults buy, your ads should be made for them. If you're a creator, your long videos already have moments older viewers would watch and share. Clipping them with that viewer in mind is a cheap way to grow.</p>
<p>That's what we do at Boomer Marketing. We build <a href="../services.html">ads</a> and <a href="../clipping.html">short-form clips</a> for the 55+ audience.</p>
<p><a class="btn" href="../services.html#contact">Talk to us about your audience</a></p>

<h2>FAQ</h2>
<dl class="faq">
<dt>Do older adults really watch short-form video?</dt><dd>Yes, and more each year. Eight in 10 adults 50+ stream video weekly{c("aarp-tech")}, and YouTube and Facebook, which both push Shorts and Reels, reach a majority of every age group{c("pew")}.</dd>
<dt>Which platform should I use to reach people over 55?</dt><dd>Start with YouTube and Facebook, since both reach most older adults{c("pew")}. TikTok is growing fast with this group{c("civic")}, but daily use among people 65+ is still low{c("pew-tiktok")}.</dd>
<dt>Are ads aimed at older people more expensive?</dt><dd>Not usually per click. The bigger risk is paying for cheap clicks that never buy{c("loomer")}. Ads built for older viewers help turn those clicks into customers.</dd>
</dl>

<h2>Sources</h2>
<ol class="sources">{srcs}</ol>
</article></section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"Boomers are watching short videos now. Most brands haven't noticed.","datePublished":"2026-12-13","author":{{"@type":"Organization","name":"Boomer Marketing"}},"publisher":{{"@type":"Organization","name":"Boomer Marketing"}}}}</script>'''
import re as _re, json as _json
_faqs = _re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', art, _re.S)
_clean = lambda t: _re.sub(r'\s+', ' ', _re.sub(r'<sup>.*?</sup>|<[^>]+>', '', t)).strip()
art += '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":_clean(q),"acceptedAnswer":{"@type":"Answer","text":_clean(a)}} for q,a in _faqs]}) + '</script>'
page(ART, "Boomers Are Watching Short Videos Now | Boomer Marketing",
 "Adults over 50 stream video every week and hold trillions in spending power, yet most ads ignore them. What that means for your ads and clips.", art, "Blog")
print("article")

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "articles.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ai_build.py")).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "zoomer.py")).read())
