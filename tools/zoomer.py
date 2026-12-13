# Zoomer Marketing: the 18-34 sister studio to Boomer Marketing. Run via tools/build.py (exec'd at the end).
ZART = "zoomer/blog/young-adults-search-on-tiktok.html"

page("zoomer/index.html", "Zoomer Marketing | Short-form marketing for 18 to 34",
 "Clips, creator-style ads and hooks for brands that sell to Gen Z and young millennials. A Boomer Marketing studio.",
f'''<section class="hero"><div class="wrap hero-grid"><div>
<div class="eyebrow">Marketing for 18 to 34</div>
<h1>You have about two seconds. Let's not waste them.</h1>
<p class="lead">Zoomer Marketing makes short-form clips, creator-style ads and hooks for brands that sell to Gen Z and young millennials. Same rules as our 55+ studio: real footage, honest numbers, small tests before big spends.</p>
<div class="actions"><a class="btn" href="#roast">Get a free Hook Roast</a><a class="btn alt" href="#pricing">See pricing</a></div>
</div><div class="photo"><img src="../assets/img/strategy-desk.jpg" alt="Brand strategy books, a marketing report and a laptop on a desk" width="1024" height="1024"></div></div></section>

<section><div class="wrap"><div class="section-head"><div class="eyebrow">What we do</div><h2>Built for the feed, not the boardroom</h2><p class="lead">Younger buyers search, compare and decide inside TikTok, Reels and Shorts. We make the stuff that works there.</p></div>
<div class="cards">
<article class="card"><div class="icon">✂️</div><h3>Clips that get finished</h3><p>Your long videos, podcasts and streams cut into vertical clips with a hook in the first two seconds, word-by-word captions and licensed music.</p></article>
<article class="card"><div class="icon">📱</div><h3>Creator-style ads</h3><p>Ads that look and sound like a real person talking, made from your own footage and product. No stock models, no fake reviews.</p></article>
<article class="card"><div class="icon">🔎</div><h3>Search-ready posts</h3><p>Captions, on-screen text and titles written around what people actually type into TikTok and YouTube search, so your clips keep getting found.</p></article>
</div></div></section>

<section class="cream"><div class="wrap"><div class="section-head"><div class="eyebrow">Why it works</div><h2>Where younger buyers actually decide</h2></div>
<div class="stats">
<div class="stat"><b>8 in 10</b><span>adults 18 to 29 use Instagram</span><small>Pew Research Center, 2025</small></div>
<div class="stat"><b>~Half</b><span>of 18 to 29 year olds open TikTok at least once a day</span><small>Pew Research Center, 2025</small></div>
<div class="stat"><b>86%</b><span>of Gen Z searched on TikTok weekly (90% on Google)</span><small>TikTok and WARC survey, via Tubefilter</small></div>
<div class="stat"><b>~75%</b><span>of Gen Z and millennials bought something mainly on a creator's word in six months</span><small>Deloitte, 2026</small></div>
</div>
<p style="text-align:center;margin-top:28px"><a class="btn" href="blog/young-adults-search-on-tiktok.html">Read the full breakdown</a></p>
</div></section>

<section id="pricing"><div class="wrap"><div class="section-head"><div class="eyebrow">Pricing</div><h2>Simple packages. No contracts.</h2><p class="lead">Pick one, send your footage, and we get to work. You keep everything we make. Ad spend, if any, is paid by you straight to the platform.</p></div>
<div class="cards tiers">
<article class="card tier"><h3>Hook Test</h3><p class="price">$329</p><p class="per">10 clips · $32.90 a clip</p><ul class="checks"><li>10 vertical clips from one long video</li><li>Hook title and captions on each</li><li>Post captions and hashtags</li></ul><a class="btn" href="#start" data-service="Hook Test">Start here</a></article>
<article class="card tier featured"><div class="tag">Best way to start</div><h3>Creator Month</h3><p class="price">$879<small>/mo</small></p><p class="per">30 clips · $29.30 a clip</p><ul class="checks"><li>30 clips from your videos each month</li><li>A posting plan for TikTok, Reels and Shorts</li><li>Monthly note on what worked, in plain English</li></ul><a class="btn" href="#start" data-service="Creator Month">Start here</a></article>
<article class="card tier"><h3>Launch Sprint</h3><p class="price">$1,650</p><p class="per">Two-week ad test</p><ul class="checks"><li>6 creator-style ads from your footage</li><li>Small test budget with a stop rule</li><li>We keep the winners and cut the rest</li></ul><a class="btn" href="#start" data-service="Launch Sprint">Start here</a></article>
</div>
<p style="text-align:center;margin-top:22px;color:var(--muted)">Get a free Hook Roast below and you'll also get 10% off your first package.</p>
</div></section>

<section id="roast" class="band"><div class="wrap" style="text-align:center">
<div class="eyebrow">Free Hook Roast 🔥</div>
<h2>Send us your account. We'll roast your hooks (nicely).</h2>
<p class="lead" style="margin:0 auto">Drop your TikTok, Instagram or YouTube handle. We'll look at the first two seconds of your last three posts and email you three rewritten hooks you can use today, plus 10% off your first package.</p>
<form class="signup roast" data-list="zoomer-roast"><input type="text" name="handle" placeholder="@yourhandle" aria-label="Your handle" required><input type="email" name="email" placeholder="Your email" aria-label="Email address" required><button class="btn" type="submit">Roast me</button></form><p class="form-msg"></p>
<p style="font-size:14px;opacity:.75;margin-top:12px">One email with your roast, then occasional tips. Unsubscribe any time.</p>
</div></section>

<section id="start" class="cream"><div class="wrap"><div class="section-head"><h2>Start a package</h2><p class="lead">Tell us what you sell and who buys it. We reply by email, usually within a day.</p></div>
<form class="form-box" data-list="zoomer-inquiry"><div class="form-grid">
<label class="field">Name<input type="text" name="name" required></label>
<label class="field">Email<input type="email" name="email" required></label>
<label class="field full">Package<select name="service"><option>Hook Test</option><option>Creator Month</option><option>Launch Sprint</option><option>Not sure yet</option></select></label>
<label class="field full">Your account or website<input type="text" name="website" placeholder="@handle or https://"></label>
<label class="field full">What are you selling, and to who?<textarea name="message"></textarea></label>
</div><button class="btn" type="submit" style="margin-top:18px">Send</button><p class="form-msg"></p></form></div></section>''', "Zoomer Home", brand="zoomer")

page("zoomer/blog/index.html", "Blog | Zoomer Marketing",
 "Sourced, practical notes on marketing to Gen Z and young millennials: short-form video, search and creators.",
'''<section class="hero" style="padding:64px 0"><div class="wrap" style="text-align:center"><div class="eyebrow">Blog</div><h1>Marketing to 18 to 34, with receipts</h1><p class="lead" style="margin:0 auto">Every number links to where it came from.</p></div></section>
<section><div class="wrap">
<a class="post-card" href="young-adults-search-on-tiktok.html"><img src="../../assets/img/insights-desk.jpg" alt="" style="max-height:340px;width:100%;object-fit:cover"><div><div class="eyebrow">Search · Short-form</div><h2 style="font-size:34px">Younger buyers search on TikTok now. Is your brand there when they do?</h2><p class="lead">Gen Z searches TikTok almost as often as Google, and most of them buy on a creator's word. Here's what to do about it.</p><span class="more" style="font-weight:700">Read the article →</span></div></a>
</div></section>''', "Blog", brand="zoomer")

ZSRC = [
 ("pew-ig", "Americans' Social Media Use 2025", "Pew Research Center", "https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/", "eight-in-ten adults ages 18 to 29 say they use Instagram"),
 ("pew-tt", "Americans' Social Media Use 2025 (daily TikTok use)", "Pew Research Center", "https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/", "Roughly half of 18- to 29-year-olds say they go on TikTok at least once a day"),
 ("warc", "TikTok says its search engine usage rivals Google among Gen Z (TikTok and WARC survey)", "Tubefilter", "https://www.tubefilter.com/2025/09/10/tiktok-search-engine-ads-new-research/", "90% of Zoomer respondents reported weekly Google Search use, while 86% of them conducted weekly searches on TikTok"),
 ("deloitte", "Long-term creator partnerships", "Deloitte Insights", "https://www.deloitte.com/global/en/insights/industry/technology/long-term-creator-partnerships.html", "For Gen Z and millennials, that share rises to nearly 75%"),
 ("ugc", "Audiences overwhelmingly prefer user-generated content over standard ads", "EMARKETER, citing dcdx", "https://www.emarketer.com/content/audiences-overwhelmingly-prefer-user-generated-content-over-standard-ads--ai", "Seventy percent of Gen Z consumers state that UGC is very helpful to their buying journey"),
 ("bofa", "Gen Z: A new economic force", "Bank of America Institute", "https://institute.bankofamerica.com/economic-insights/genz-new-economic-force.html", "they will have globally amassed $36 trillion in income"),
]
ZIDX = {k: i+1 for i,(k,*_) in enumerate(ZSRC)}
def zc(k): return f'<sup><a href="#src-{k}">[{ZIDX[k]}]</a></sup>'
zsrcs = "".join(f'<li id="src-{k}"><a href="{u}" rel="noopener">{t}</a>, {p}. Quote: “{q}” <em>Checked Dec 13, 2026.</em></li>' for k,t,p,u,q in ZSRC)
zart = f'''<section><article class="wrap article">
<div class="eyebrow">Search · Short-form</div>
<h1>Younger buyers search on TikTok now. Is your brand there when they do?</h1>
<p class="meta">By Zoomer Marketing · December 13, 2026 · 5 minute read</p>
<div class="quick"><b>Quick answer:</b> In a TikTok and WARC survey, 86% of Gen Z searched on TikTok every week, close to the 90% who used Google{zc("warc")}. Nearly 75% of Gen Z and millennials bought something mainly because a creator recommended it{zc("deloitte")}. If your brand only shows up on Google and in polished ads, you're missing where a lot of young buyers decide.</div>

<h2>They live in the short-form feed</h2>
<p>Eight in 10 adults ages 18 to 29 use Instagram{zc("pew-ig")}. Roughly half of them open TikTok at least once a day{zc("pew-tt")}. That's not a side channel. For a lot of younger buyers, it's the main way they see anything new.</p>

<h2>Search moved into the app</h2>
<p>Here's the bigger shift. In a survey TikTok ran with the marketing research firm WARC, 86% of Gen Z respondents searched on TikTok every week. Ninety percent used Google{zc("warc")}. That's nearly a tie.</p>
<p>One honest caveat: TikTok helped run that survey, so it has a reason to like the result. Still, the direction matches what most of us see. People look up a restaurant, a skincare product or a "best budget headphones" video right inside the app.</p>
<p>That changes how you write a post. The words in your caption, the text on screen and what you say out loud are all things the app can read and match to a search. A clip titled "my thoughts lol" won't be found. A clip that says "best carry-on bag under $100" can keep getting views for months.</p>

<h2>They trust people more than ads</h2>
<p>Deloitte found that nearly 75% of Gen Z and millennial buyers bought something in the past six months mainly because of a creator's recommendation or sponsorship{zc("deloitte")}. In another survey, 70% of Gen Z said content made by real users is very helpful when they're deciding what to buy{zc("ugc")}.</p>
<p>So a glossy ad that looks like an ad gets scrolled past. A real person holding the product and talking straight to the camera gets watched.</p>

<h2>And the money is growing</h2>
<p>Bank of America's researchers expect Gen Z to earn $36 trillion in income worldwide within roughly the next five years{zc("bofa")}. Brands that earn their trust now get to keep it as that income grows.</p>

<h2>What to do this week</h2>
<ul>
<li><b>Say the point in the first two seconds.</b> Put the hook on screen in big text too, since many people watch with the sound off.</li>
<li><b>Write for search.</b> Use the words a buyer would type: the product, the problem, the price range.</li>
<li><b>Show a real person and the real product.</b> Your own footage beats stock video every time.</li>
<li><b>Post clips, not one big video.</b> One 20-minute video can become 10 short clips, each one a new chance to be found.</li>
<li><b>Test small first.</b> Put a little money behind the two or three clips that already do well on their own. Stop anything that doesn't earn its keep.</li>
</ul>

<h2>How we can help</h2>
<p>That's what we do at Zoomer Marketing. We turn your footage into clips and creator-style ads built for the feed and for in-app search. Not sure where to start? Get a <a href="../index.html#roast">free Hook Roast</a> and we'll rewrite three of your hooks for you.</p>
<p><a class="btn" href="../index.html#roast">Get my free Hook Roast</a></p>

<h2>FAQ</h2>
<dl class="faq">
<dt>Do Gen Z really use TikTok instead of Google?</dt><dd>Not instead of, but almost as often. In TikTok's survey with WARC, 86% of Gen Z searched TikTok weekly and 90% used Google{zc("warc")}.</dd>
<dt>Which platform should I start with to reach 18 to 34?</dt><dd>Instagram reaches about 8 in 10 adults 18 to 29{zc("pew-ig")}, and about half of them use TikTok daily{zc("pew-tt")}. Most brands should post the same clips on both, plus YouTube Shorts.</dd>
<dt>Do I need influencers?</dt><dd>Not to start. Creator-style videos made from your own footage can work too, since younger buyers trust content that feels real{zc("ugc")}. Paid creator deals can come later, once you know which messages work.</dd>
</dl>

<h2>Sources</h2>
<ol class="sources">{zsrcs}</ol>
</article></section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"Younger buyers search on TikTok now. Is your brand there when they do?","datePublished":"2026-12-13","author":{{"@type":"Organization","name":"Zoomer Marketing"}},"publisher":{{"@type":"Organization","name":"Boomer Marketing"}}}}</script>'''
page(ZART, "Younger Buyers Search on TikTok Now | Zoomer Marketing",
 "Gen Z searches TikTok almost as often as Google, and most buy on a creator's word. What that means for your brand's clips and ads.", zart, "Blog", brand="zoomer")
print("zoomer")
