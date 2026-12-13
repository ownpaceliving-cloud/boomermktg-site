# Sourced articles for the Boomer blog. Exec'd from build.py (uses page()).
# Each article: sources list (key, title, publisher, url, exact quote) and an HTML body
# where {c("key")} adds a numbered citation. Every number must cite a source.

def build_article(path, title, seo_title, desc, eyebrow, date, minutes, srcs, body_fn):
    idx = {k: i+1 for i,(k,*_) in enumerate(srcs)}
    def c(k): return f'<sup><a href="#src-{k}">[{idx[k]}]</a></sup>'
    lis = "".join(f'<li id="src-{k}"><a href="{u}" rel="noopener">{t}</a>, {p}. Quote: “{q}” <em>Checked {date}.</em></li>' for k,t,p,u,q in srcs)
    html = f'''<section><article class="wrap article">
<div class="eyebrow">{eyebrow}</div>
<h1>{title}</h1>
<p class="meta">By Boomer Marketing · {date} · {minutes} minute read</p>
{body_fn(c)}
<h2>Sources</h2>
<ol class="sources">{lis}</ol>
</article></section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{title}","datePublished":"2026-12-13","author":{{"@type":"Organization","name":"Boomer Marketing"}},"publisher":{{"@type":"Organization","name":"Boomer Marketing"}}}}</script>'''
    import re as _re, json as _json
    faqs = _re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', body_fn(c), _re.S)
    if faqs:
        clean = lambda t: _re.sub(r'\s+', ' ', _re.sub(r'<sup>.*?</sup>|<[^>]+>', '', t)).strip()
        html += '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":clean(q),"acceptedAnswer":{"@type":"Answer","text":clean(a)}} for q,a in faqs]}) + '</script>'
    page(path, seo_title, desc, html, "Blog")
    print("article", path)

DATE = "December 13, 2026"

# ---------- 1. Where 55+ households spend ----------
SPEND = [
 ("fred65", "Total Average Annual Expenditures by Age: Age 65 or over", "FRED, St. Louis Fed (BLS Consumer Expenditure Survey)", "https://fred.stlouisfed.org/series/CXUTOTALEXPLB0407M", "2025: 64,445 (U.S. dollars, annual)"),
 ("fred55", "Total Average Annual Expenditures by Age: from Age 55 to 64", "FRED, St. Louis Fed (BLS Consumer Expenditure Survey)", "https://fred.stlouisfed.org/series/CXUTOTALEXPLB0406M", "2025: 85,442 (U.S. dollars, annual)"),
 ("mtn", "Retirees Spend $61,432 a Year on Average. Here's Where the Money Goes", "Money Talks News (BLS 2024 data, linked to FRED)", "https://www.moneytalksnews.com/retirees-spend-a-year-on-average-heres-where-the-money-goes/", "Retirees Spend $61,432 a Year on Average"),
 ("axios", "Gray matters (AARP Longevity Economy Outlook)", "Axios", "https://www.axios.com/2026/06/02/seniors-boomers-aarp-economy", "Americans age 50 and older generated $12.5 trillion in economic activity in the U.S. in 2024"),
 ("aarp-spend", "2026 Tech Trends and Adults 50-Plus", "AARP Research", "https://www.aarp.org/pri/topics/technology/internet-media-devices/2026-technology-trends-older-adults/", "On average older adults spent $756 on technology."),
 ("grand", "New AARP Research Reveals $900 Billion Grandparent Economy", "AARP", "https://www.aarp.org/press/releases/2026-06-15-grandparents-study/", "On average, grandparents report spending $2,654 per year on all grandchildren combined"),
]
def spend_body(c): return f'''<div class="quick"><b>Quick answer:</b> Households run by someone 55 to 64 spent about $85,400 in 2025{c("fred55")}. Households 65 and up spent about $64,400{c("fred65")}. After housing and cars, their money goes to food, health care, gifts to family and fun{c("mtn")}. Those last two are where most brands can actually win.</div>

<h2>The short version</h2>
<p>People over 50 are not a small slice of the market. Americans 50 and older generated $12.5 trillion in U.S. economic activity in 2024{c("axios")}. But "over 50" covers two very different shoppers. Knowing which one you're talking to changes your ads.</p>

<h2>55 to 64: peak earners, still spending big</h2>
<p>Households led by someone 55 to 64 spent $85,442 on average in 2025{c("fred55")}. Many are still working. Many are also helping grown kids and aging parents at the same time.</p>
<p>For a brand, this is the shopper who buys for three generations. They'll buy the gadget for themselves, the gift for the grandkid and the grab bar for Mom, often in the same month.</p>

<h2>65 and older: less income, very steady habits</h2>
<p>Households led by someone 65 or older spent $64,445 on average in 2025{c("fred65")}. That's lower, but it's steady money. Retirement income doesn't swing much from month to month.</p>
<p>Here's roughly where it went in 2024, using Bureau of Labor Statistics data{c("mtn")}:</p>
<ul>
<li><b>Housing:</b> about $22,200, the biggest line by far.</li>
<li><b>Transportation:</b> about $9,500.</li>
<li><b>Food:</b> about $7,900, with roughly a third of it eaten out.</li>
<li><b>Health care:</b> about $7,800.</li>
<li><b>Cash gifts and contributions:</b> about $3,200.</li>
<li><b>Entertainment:</b> about $3,000.</li>
</ul>

<h2>The categories marketers miss</h2>
<p>Most brands only think "health care" when they think older customers. Look at the list again. Gifts and entertainment together come to about $6,200. That's more than these households spend on groceries{c("mtn")}.</p>
<p>Grandkids are a big part of that. AARP found grandparents spend $2,654 a year on average across all their grandchildren{c("grand")}. That's toys, clothes, birthday money, school costs and holidays.</p>
<p>Tech is another one. Adults 50 and older spent $756 on technology on average in AARP's survey{c("aarp-spend")}. They buy phones, tablets, smart TVs and the gear that goes with them.</p>

<h2>What this means for your ads</h2>
<ul>
<li><b>Sell the gift, not just the product.</b> A lot of 55+ spending is for someone else. Show who it's for.</li>
<li><b>Pick your age band.</b> A 58-year-old and a 78-year-old don't shop alike. Split your audiences and your creative.</li>
<li><b>Be clear about price and shipping.</b> Steady budgets mean careful buyers. Surprises at checkout lose them.</li>
<li><b>Show the real product.</b> Real photos, big text and a plain promise build more trust than stock models.</li>
</ul>
<p>We run our own store for older adults, Own Pace Living, and we test these ideas there first. Want help reaching this buyer? <a href="../services.html">See our services</a>.</p>
<p><a class="btn" href="../services.html#contact">Talk to us about your audience</a></p>

<h2>FAQ</h2>
<dl class="faq">
<dt>How much do people 65 and older spend a year?</dt><dd>Households led by someone 65 or older spent $64,445 on average in 2025, per Bureau of Labor Statistics data{c("fred65")}.</dd>
<dt>Do people 55 to 64 spend more than younger groups?</dt><dd>They spend a lot. Their households averaged $85,442 in 2025{c("fred55")}. Many are in their peak earning years and buying for family too.</dd>
<dt>What do seniors spend the most money on?</dt><dd>Housing comes first, then transportation, food and health care{c("mtn")}. Gifts and entertainment follow, and those are easier for most brands to sell into.</dd>
</dl>'''

build_article("blog/where-55-plus-spend-their-money.html",
 "Where people over 55 actually spend their money",
 "Where People Over 55 Spend Their Money (2025 Data) | Boomer Marketing",
 "Households 55-64 spent about $85,400 in 2025 and 65+ about $64,400. Here's where the money goes and which categories brands miss.",
 "Spending · Data", DATE, 5, SPEND, spend_body)

# ---------- 2. How boomers shop for gifts ----------
GIFT = [
 ("bv", "What drives 55+ holiday shoppers", "Bazaarvoice (Holiday Consumer Report 2025)", "https://www.bazaarvoice.com/blog/what-influences-boomers-holiday-shopping-decisions/", "Good old-fashioned written product reviews are still kings, valued by 61% of this group."),
 ("bv-mall", "What drives 55+ holiday shoppers (where they start)", "Bazaarvoice", "https://www.bazaarvoice.com/blog/what-influences-boomers-holiday-shopping-decisions/", "Over half (51%) of boomer holiday shoppers start their holiday gift hunt by heading to the mall."),
 ("bv-online", "What drives 55+ holiday shoppers (online)", "Bazaarvoice", "https://www.bazaarvoice.com/blog/what-influences-boomers-holiday-shopping-decisions/", "A good portion (27%) will do most of their shopping online with some in-store visits"),
 ("bv-social", "What drives 55+ holiday shoppers (social media)", "Bazaarvoice", "https://www.bazaarvoice.com/blog/what-influences-boomers-holiday-shopping-decisions/", "A significant 53% say social media has no influence on their holiday purchases."),
 ("bv-creators", "What drives 55+ holiday shoppers (creators)", "Bazaarvoice", "https://www.bazaarvoice.com/blog/what-influences-boomers-holiday-shopping-decisions/", "A massive 88% of those 55 and older are not influenced by content creators when holiday shopping."),
 ("bv-balance", "What drives 55+ holiday shoppers (balanced reviews)", "Bazaarvoice", "https://www.bazaarvoice.com/blog/what-influences-boomers-holiday-shopping-decisions/", "nearly half (48%) look for a balance of both positive and negative feedback"),
 ("civic", "Older consumers trust traditional ads but are influenced to buy through digital channels", "EMARKETER, citing CivicScience", "https://www.emarketer.com/content/older-consumers-trust-traditional-ads-influenced-buy-through-digital-channels", "42% of the cohort say their purchases are swayed by at least one digital channel"),
 ("civic-social", "Older consumers trust traditional ads (social ads)", "EMARKETER, citing CivicScience", "https://www.emarketer.com/content/older-consumers-trust-traditional-ads-influenced-buy-through-digital-channels", "social ads have overtaken search as the most impactful digital format"),
 ("grand", "New AARP Research Reveals $900 Billion Grandparent Economy", "AARP", "https://www.aarp.org/press/releases/2026-06-15-grandparents-study/", "9 in 10 grandparents (90%) provide financial support for grandkids."),
 ("grand-172", "New AARP Research Reveals $900 Billion Grandparent Economy ($172 billion)", "AARP", "https://www.aarp.org/press/releases/2026-06-15-grandparents-study/", "Grandparents currently contribute over $172 billion in direct financial support to grandchildren each year."),
]
def gift_body(c): return f'''<div class="quick"><b>Quick answer:</b> Shoppers 55 and older read written reviews{c("bv")}, often start at the mall{c("bv-mall")} and mostly ignore influencers{c("bv-creators")}. But digital ads still move them: 42% say at least one digital channel sways what they buy{c("civic")}. Win them with honest reviews, clear gift ideas and ads that show the real product.</div>

<h2>Grandparents are a gift economy of their own</h2>
<p>Start with who they're buying for. Nine in 10 grandparents give financial support to their grandkids{c("grand")}. Altogether that's over $172 billion a year{c("grand-172")}.</p>
<p>So a big share of 55+ shopping is gift shopping. The buyer is older. The person who uses the product might be six.</p>

<h2>They still like stores, but they buy online too</h2>
<p>Over half of boomer holiday shoppers start their gift hunt at the mall{c("bv-mall")}. That doesn't mean they skip the web. About 27% do most of their shopping online, with a few store trips mixed in{c("bv-online")}.</p>
<p>Many browse in person and buy later on a phone or laptop. Your site needs to be easy to find again, with big buttons and a simple checkout.</p>

<h2>Reviews beat influencers</h2>
<p>This is the clearest split from younger shoppers. Written product reviews matter to 61% of this group{c("bv")}. Nearly half want to see both good and bad feedback{c("bv-balance")}.</p>
<p>Influencers? 88% of shoppers 55 and older say content creators don't sway their holiday buying{c("bv-creators")}. And 53% say social media has no effect on their holiday purchases at all{c("bv-social")}.</p>
<p>The lesson: don't fake polish. A product page with real reviews, warts and all, earns more trust than a perfect influencer clip.</p>

<h2>Ads still work. The right kind.</h2>
<p>Here's the twist. Older shoppers say they trust TV and print ads most, but they buy through digital channels. CivicScience found 42% of adults 55+ say at least one digital channel sways their purchases{c("civic")}. Social ads have now passed search as the digital format with the most pull{c("civic-social")}.</p>
<p>So the ad gets them to look. The reviews and the product page close the sale.</p>

<h2>A simple playbook for 55+ gift buyers</h2>
<ul>
<li><b>Make it a gift idea.</b> Say who it's for: "for the grandkid who has everything."</li>
<li><b>Show the real thing.</b> Real product photos, not models. Show size and detail up close.</li>
<li><b>Put reviews up front.</b> Keep the honest ones. Never write fake ones.</li>
<li><b>Make a gift guide.</b> Older shoppers like a short, clear list of picks.</li>
<li><b>Spell out shipping dates.</b> Gift buyers need to know it arrives on time.</li>
</ul>
<p>We use this playbook on our own store, Own Pace Living, before we sell it to anyone else. <a href="../services.html">See how we can help</a>, or read <a href="where-55-plus-spend-their-money.html">where people over 55 spend their money</a>.</p>
<p><a class="btn" href="../services.html#contact">Talk to us about your audience</a></p>

<h2>FAQ</h2>
<dl class="faq">
<dt>Do older shoppers trust influencers?</dt><dd>Mostly no. 88% of shoppers 55+ say content creators don't influence their holiday shopping{c("bv-creators")}. Written reviews carry more weight{c("bv")}.</dd>
<dt>Do social media ads work on people over 55?</dt><dd>Yes. CivicScience found social ads have passed search as the most impactful digital ad format for this group{c("civic-social")}.</dd>
<dt>How much do grandparents spend on grandkids?</dt><dd>Grandparents give over $172 billion a year in direct financial support to grandchildren{c("grand-172")}.</dd>
</dl>'''

build_article("blog/how-boomers-shop-for-gifts.html",
 "How boomers shop for gifts, and what actually makes them buy",
 "How Boomers Shop for Gifts: Reviews, Ads and Grandkids | Boomer Marketing",
 "Shoppers 55+ trust written reviews, ignore influencers and still buy through social ads. A sourced playbook for reaching older gift buyers.",
 "Shopping habits · Gifts", DATE, 5, GIFT, gift_body)
