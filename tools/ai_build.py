# "Make money with AI" build-in-public guide. Exec'd from build.py (uses page(), build_article style).
# RULES for this page: every number is real and dated; no income promises; screenshots are of our own live pages.
# Update the SCOREBOARD below whenever real numbers change (revenue, orders, spend), then rebuild.

AI_DATE = "December 13, 2026"
SCOREBOARD = [  # (big number, label, small note)
 ("5 days", "from blank page to two live businesses", "Dec 9 to Dec 13, 2026"),
 ("50+", "updates shipped to the two sites", "42 to Own Pace Living, 8 to this site"),
 ("$0", "spent on ads", "Free promotion only until sales can pay for ads"),
 ("$0", "in sales so far", "We'll update this the day it changes"),
]
AI_SRC = [
 ("ftc-ai", "FTC Announces Crackdown on Deceptive AI Claims and Schemes", "Federal Trade Commission, Sept. 2024", "https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes", "the scheme has defrauded consumers of at least $25 million."),
 ("ftc-ai2", "FTC Announces Crackdown on Deceptive AI Claims and Schemes", "Federal Trade Commission, Sept. 2024", "https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-announces-crackdown-deceptive-ai-claims-schemes", "AI-powered tools would help consumers quickly earn thousands of dollars a month in passive income"),
 ("ftc-earn", "FTC Proposes Rule Changes and New Rule to Deter Deceptive Earnings Claims", "Federal Trade Commission, Jan. 2025", "https://ftc.gov/news-events/news/press-releases/2025/01/ftc-proposes-rule-changes-new-rule-deter-deceptive-earnings-claims-multilevel-marketers-money-making", "Phony claims about likely earnings lure people looking for honest income into spending thousands"),
]

def _shot(f, alt, cap):
    return f'<figure class="shot"><img src="../assets/img/build/{f}.jpg" alt="{alt}" width="1280" height="800" loading="lazy"><figcaption>{cap}</figcaption></figure>'

def _signup(where):
    return f'''<div class="buildlog" id="{where}">
<div class="eyebrow">The Friday build log</div>
<h3>Watch the numbers change in real time.</h3>
<p>One email a week: what we built, what it cost, and what sold, zeros included. Plus that week's best AI prompt, ready to paste. Free. Unsubscribe any time.</p>
<form class="signup" data-list="build-log" style="margin:16px 0 0;max-width:none"><input type="email" name="email" placeholder="Your email address" aria-label="Email address" required><button class="btn" type="submit">Send me the build log</button></form><p class="form-msg"></p>
</div>'''

def ai_body(c):
    stats = "".join(f'<div class="stat"><b>{b}</b><span>{s}</span><small>{n}</small></div>' for b,s,n in SCOREBOARD)
    return f'''<div class="quick"><b>Quick answer:</b> We're building two real businesses with AI tools, in public, and showing every step: an online gift shop for older adults and the marketing studio you're reading right now. Five days in, both are live, we've spent $0 on ads and we haven't made a sale yet. Below is exactly what we built, which free tools did it, and the copy-paste prompts we used, so you can start your own this week instead of watching from the sidelines.</div>

<h2>The scoreboard (real, updated as it changes)</h2>
<div class="stats ai-stats">{stats}</div>
<p class="meta" style="margin-top:10px">Last updated {AI_DATE}. No made-up numbers. If something sells, this board changes first.</p>

<h2>Why we're showing you the $0</h2>
<p>Most "make money with AI" content shows you a screenshot of a big number and sells you a course. The FTC has been suing those sellers. One scheme promised "AI-powered tools" would help people "quickly earn thousands of dollars a month in passive income"{c("ftc-ai2")}. The FTC says it took at least $25 million from people{c("ftc-ai")}. Its consumer chief put it plainly: "Phony claims about likely earnings lure people looking for honest income into spending thousands"{c("ftc-earn")}.</p>
<p>So we're doing the opposite. No course. No promises. Just a live build with the real numbers, starting from zero. If it works, you'll see it happen. If something flops, you'll see that too, and skip our mistake.</p>

<h2>Day by day: what AI built in five days</h2>
<ol class="steps ai-days">
<li><b>Day 1: A name, a domain and a website</b>Picked the name Own Pace Living, bought the domain, and had AI write a full website in plain code. It's hosted free on GitHub Pages. We tried Wix and Squarespace first and switched away from both, so you can skip that detour.</li>
<li><b>Day 2: Email signups and a money plan</b>Free email signups that land in a Google Sheet. Signed up for free affiliate programs. Started a blog of buying guides written for older adults, every fact checked against a source.</li>
<li><b>Day 3: Our own products, no inventory</b>Connected Printful (print on demand) and Stripe (payments). A customer uploads a family photo and sees a real preview of their blanket, mug or ornament before paying. Printful prints and ships it. We never touch a box.</li>
<li><b>Day 4: Live checkout, a YouTube channel and a second business</b>Real payments switched on. A YouTube Shorts channel went up with its first video. And this site, Boomer Marketing, went live, with a free video clipping tool built in.</li>
<li><b>Day 5: Write, publish, repeat</b>Sourced articles on how people over 55 spend money, a section for younger audiences, and this guide.</li>
</ol>

{_shot("opl-home", "Own Pace Living home page", "Own Pace Living, our gift shop for older adults. Built by AI from a free Wix design, hosted free.")}

<h2>5 ways to make money with AI (and our real example of each)</h2>
<p>None of these are new ideas. What's new is that AI does most of the building, so one person can run all five. Here's each one, what AI actually did, what you still have to do, and where we are with it today.</p>

<h3>1. Print-on-demand gifts</h3>
<p><b>Our example:</b> family photo blankets, mugs and ornaments on Own Pace Living. Customer uploads a photo, sees the real product, pays. Printful makes and ships it.</p>
<p><b>What AI did:</b> wrote the product pages, the photo preview and the checkout code, and set prices using simple pricing psychology.<br><b>What you still do:</b> pick products people already want, and say yes to each order.<br><b>Cost to start:</b> $0. Printful and Stripe are free to join. They take their cut when something sells.<br><b>Our status:</b> live checkout, no orders yet.</p>
{_shot("opl-blanket", "Family photo blanket product page with a your-photo-here preview", "Our photo blanket page. The customer sees their own photo on a real Printful preview before paying.")}

<h3>2. Affiliate buying guides</h3>
<p><b>Our example:</b> 11 buying guides, like gifts for aging parents and the best reacher grabbers. When a reader buys through a link, the store pays a small commission.</p>
<p><b>What AI did:</b> researched, wrote and fact-checked each guide, with sources.<br><b>What you still do:</b> choose topics people search for, and keep it honest (we only recommend real products and say how we get paid).<br><b>Cost to start:</b> $0.<br><b>Our status:</b> guides are live. Amazon needs 3 sales in 180 days to keep an account open. We're at 0 of 3.</p>
{_shot("opl-guide", "A buying guide titled Practical gifts for aging parents", "One of our guides. Every page says up front how we make money.")}

<h3>3. A free tool that brings people in</h3>
<p><b>Our examples:</b> a free "send a smile to the grandkids" photo card maker, and Clip Studio, a free tool that cuts long videos into short clips.</p>
<p><b>What AI did:</b> built both tools from a one-paragraph description.<br><b>What you still do:</b> pick a tool your future customers would actually use, then point them to what you sell.<br><b>Cost to start:</b> $0. Both run in the visitor's browser, so there's no server bill.</p>
{_shot("opl-card", "Free photo card maker page", "Free tools get shared. Shared tools bring visitors you didn't pay for.")}

<h3>4. Faceless short videos</h3>
<p><b>Our example:</b> an Own Pace Living YouTube Shorts channel. Short product stories, made from free stock clips in Canva, with the affiliate link and a disclosure in the description.</p>
<p><b>What AI did:</b> wrote the scripts and the descriptions.<br><b>What you still do:</b> check every video tells a clear story in 30 to 60 seconds, and post on a schedule.<br><b>Cost to start:</b> $0.</p>

<h3>5. Sell what you learned as a service</h3>
<p><b>Our example:</b> this site. Everything we test on the shop becomes a service we can offer to brands that sell to people over 55.</p>
<p><b>What AI did:</b> built the site, the clipping tool and the sourced articles.<br><b>What you still do:</b> prove it on your own business first, so you have something real to show.</p>
{_shot("boomer-home", "Boomer Marketing home page", "Boomer Marketing. The shop is the lab, the agency sells what works.")}

{_signup("join")}

<h2>The free tools we actually use</h2>
<ul>
<li><b>An AI assistant</b> to write code, pages, guides and scripts. This is the one paid subscription.</li>
<li><b>GitHub Pages</b> to host both websites for free.</li>
<li><b>Google Sheets and Apps Script</b> for email signups and to connect the shop, free.</li>
<li><b>Printful</b> to print and ship products, free to join.</li>
<li><b>Stripe</b> for payments, no monthly fee.</li>
<li><b>Canva</b> (free plan) and <b>Pexels</b> (free stock video) for Shorts.</li>
</ul>
<p>The only other cost: the two domain names. That's it. Our rule is no paid tools and no paid ads until sales can pay for them.</p>

<h2>Copy-paste prompts to start today</h2>
<p>These are close to what we typed. Swap in your own idea.</p>
<ol>
<li><b>Find the idea:</b> "I want to sell to [who]. List 10 everyday problems they have that a gift or product could fix, and say which ones people already search for."</li>
<li><b>Build the site:</b> "Build me a simple website in plain HTML and CSS for [business name]. Large text, high contrast, easy to read. Pages: home, shop, about, help, privacy. Make it work on phones."</li>
<li><b>Write a guide:</b> "Write a buying guide on [topic] for [who]. Every fact needs a source link. Plain words, short sentences. Say up front that we may earn a commission."</li>
<li><b>Add a signup:</b> "Add an email signup that saves to a Google Sheet using a free Apps Script. Give me the script and step-by-step setup."</li>
<li><b>Plan a Short:</b> "Write a 40-second YouTube Short script about [product]. Hook in the first 2 seconds, one clear story, a soft call to action."</li>
</ol>

<h2>The mistakes, so you can skip them</h2>
<ul>
<li><b>We switched platforms twice</b> (Wix, then Squarespace, then plain code) in the first two days. Pick one and go.</li>
<li><b>We almost used AI-made product photos.</b> We don't. Shoppers want to see the real thing, so we only use real photos from our print partner and real screenshots like the ones on this page.</li>
<li><b>We pasted secret keys into a chat</b> while connecting the shop, then had to replace them. Keep keys in one safe place.</li>
<li><b>We wanted to run ads on day 2.</b> We made a rule instead: free promotion first, ads only on what already works.</li>
</ul>

<h2>Why start now</h2>
<p>Not because of a countdown timer. Because the calendar is real. Gift shops live on holidays, and the next ones are Valentine's Day on February 14 and Mother's Day in May. A site you start this week has time to get found before then. One you start in April mostly doesn't.</p>
<p>And because it's cheap to try. Everything above cost us two domain names and an AI subscription. The worst case is you learn a lot and lose very little.</p>

<h2>What we can't promise</h2>
<p>We haven't made money from this yet, so we can't tell you what you'll make. Nobody honestly can. Most small online businesses earn little or nothing at first. If anyone shows you guaranteed income from "AI", walk away{c("ftc-ai")}. What we can promise: we'll keep posting the real numbers, good or bad.</p>

{_signup("join-bottom")}

<h2>FAQ</h2>
<dl class="faq">
<dt>Can you really make money with AI?</dt><dd>AI can build the pieces of a business: websites, product pages, guides, scripts. The money still comes from real customers buying something they want. We're five days in with $0 in sales, and we're showing the journey as it happens.</dd>
<dt>How much does it cost to start?</dt><dd>For us: two domain names and an AI subscription. Hosting, signups, payments and print-on-demand were free to set up. Those services take a fee when something sells.</dd>
<dt>Do I need to know how to code?</dt><dd>No. We describe what we want in plain English and the AI writes the code. You do need patience to test it and fix what breaks.</dd>
<dt>Are you selling a course?</dt><dd>No. This page and the build log are free. We run a marketing studio for brands that sell to people over 55. That's how this site makes money.</dd>
</dl>'''

build_article("blog/make-money-with-ai-build-in-public.html",
 "How we're using AI to build two businesses from $0, in public",
 "How to Make Money with AI: Our Real Build, From $0 | Boomer Marketing",
 "We built an online gift shop and a marketing studio with AI in 5 days, spending $0 on ads. Every step, free tool, prompt and real number, including the zeros.",
 "Build in public · AI", AI_DATE, 9, AI_SRC, ai_body)
