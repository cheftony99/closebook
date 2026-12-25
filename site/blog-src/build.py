"""Builds closebookhq.com/blog from the posts below.

Run:  python3 site/blog-src/build.py
Writes site/public/blog/**, site/public/sitemap.xml and site/public/robots.txt.
To add a post: add a dict to POSTS (newest first) and run again.
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
SITE = "https://closebookhq.com"
AUTHOR = "Tony Marciante"
AUTHOR_LINE = "Tony Marciante, restaurant owner and founder of CloseBook"

CANOPY = "https://www.getcanopy.com/blog/document-management-accounting-firm-study/"
WK = "https://www.wolterskluwer.com/en/news/wolters-kluwer-annual-accounting-survey-reveals-top-5-challenges-and-2023-goals"

CTA = """<aside class="cta">
  <h2>See CloseBook</h2>
  <p>Take the <a href="/tour/">screen-by-screen tour</a> or open the <a href="https://app.closebookhq.com/#try">live demo</a> with sample accounts, no sign-up needed. The first 25 founding firms get 50% off their first year, at a locked-in price.</p>
  <div class="ctas"><a class="btn pri" href="/#start">Get early access</a><a class="btn" href="/tour/">Take the tour</a></div>
</aside>"""

POSTS = [
 {
  "slug": "stop-chasing-clients-for-bank-statements",
  "title": "How to stop chasing clients for bank statements",
  "seo_title": "How to Stop Chasing Clients for Bank Statements (8 Fixes) | CloseBook",
  "description": "Eight practical changes accounting firms can make to stop chasing clients for bank statements every month, from a restaurant owner who has been the client.",
  "date": "2026-12-19",
  "minutes": 6,
  "body": f"""
<p>Every month, a lot of accounting work waits on paperwork that someone else has. The bank statement is in the client's inbox. The payroll report is on a payroll site. The card statement is wherever the client last downloaded it. Until those arrive, the close waits.</p>
<p>In a 2022 survey, <a href="{CANOPY}">69% of U.S. accountants</a> said they spend too much time gathering documents from clients. In a separate 2022 survey of 1,983 U.S. accounting firms by <a href="{WK}">Wolters Kluwer</a>, the #1 challenge firms named was late and unprepared clients.</p>
<p>I'm not an accountant. I've spent 39 years in the restaurant business, and I've been the client on the other end of those requests. From that side, I can tell you that most late clients aren't trying to be difficult. Sending statements is just one more task in a week full of them, and it's often unclear exactly what's needed.</p>
<p>The good news is that a lot of the chase can be designed out. Here are the changes I'd make, whether or not you ever use my software.</p>

<h2>1. Replace "send me your statements" with a fixed list</h2>
<p>A general request puts the work of figuring out what's needed on the client. They have to remember which accounts you use, which months you want, and whether payroll counts.</p>
<p>A fixed list does that work for them. For each client, write down every recurring document: each bank account, each card, payroll, sales tax, merchant or POS reports, loan statements, vendor statements. Name each one by account and, where it helps, the last four digits.</p>
<p>Once the list exists, "what's still missing?" becomes a quick check instead of a guessing game.</p>

<h2>2. Give each item its own due day</h2>
<p>One deadline for everything sounds tidy, but it often backfires. If the client thinks they need to send it all at once, they may wait until they have it all. Meanwhile, the bank statement you could have reconciled on the 10th sits with the sales tax paperwork you don't need until the 20th.</p>
<p>Give each item its own due day. Clients can send things as they're ready, and your team can start earlier.</p>

<h2>3. Make the list visible to the client</h2>
<p>This is the change that matters most, and it's the one most often skipped. If the list lives only on your side, the client finds out what's missing when you tell them. That means a follow-up email, and often a reply asking which items you mean.</p>
<p>When the client can see the same list, with what's received and what's still open, many of those follow-ups never need to happen.</p>

<h2>4. Chase only what's missing</h2>
<p>When you do follow up, be specific. Name the item, the account and the month. Skip anything already received. Include a direct way to send it, like an upload link, so the client doesn't have to find the right place.</p>
<p>A reminder that says "still need the Capital One card statement for November" is easy to act on. A reminder that says "still need a few things" starts another round of email.</p>

<h2>5. Check files when they arrive</h2>
<p>Chasing isn't only about missing files. It's also about files that arrive but can't be used: the wrong month, missing pages, or a scan nobody can identify.</p>
<p>Check each document the day it comes in. Is it the right account and period? Are all the pages there? Does the opening balance match last month's closing balance? If something is wrong, send it back right away with a short note. The client still remembers the details, and you avoid finding the problem at year-end.</p>

<h2>6. Remove the login hurdle</h2>
<p>A client who logs in once a month is likely to forget the password. Then the statement waits while someone resets it. If your process depends on a client portal, make signing in as easy as possible. Fewer steps at the door means fewer delays.</p>

<h2>7. Make it the same every month</h2>
<p>Clients learn routines. If the request looks the same every month, with the same items and the same due days, they get used to it. If it changes shape each time, they have to relearn it. Set the list up once and keep it steady.</p>

<h2>8. Close the loop</h2>
<p>When the month is done, let the client know, and give them a place to find the finished reports. It tells them their effort led somewhere, and it gives them one spot to look next time someone asks for last quarter's P&amp;L.</p>

<h2>Where CloseBook fits</h2>
<p>I built CloseBook around these ideas. It's a monthly close portal where the firm and each business client share one checklist. The firm sets up the list once, and it repeats. Clients see what's left to send and upload each statement onto its line. The AI reads each file, matches it to the checklist, and flags problems like missing pages or the wrong month. The firm clicks Accept or sends the file back with a note. Clients sign in with a one-time code, and it's free for them.</p>
<p>Email-in and automatic bank, POS and payroll pulls are marked early access and are rolling out with founding firms.</p>
<p>For a ready-to-use list, see <a href="/blog/month-end-close-checklist/">a month-end close checklist your clients will actually follow</a>.</p>
"""
 },
 {
  "slug": "month-end-close-checklist",
  "title": "A month-end close checklist your clients will actually follow",
  "seo_title": "Month-End Close Checklist for Clients (Free Template) | CloseBook",
  "description": "What makes a month-end close checklist client-friendly, a starter template of documents and due days, and a simple monthly rhythm for accounting firms.",
  "date": "2026-12-19",
  "minutes": 5,
  "body": """
<p>Most firms have some kind of checklist for the monthly close. The harder question is whether clients follow it. A checklist that lives in a spreadsheet on your side, or in the body of an email that gets buried, doesn't change much. A checklist clients actually follow has a few specific traits.</p>
<p>I'm a restaurant operator, not an accountant. I built CloseBook after years of sending monthly statements to my own CPA, so this is written with the client in mind. Here's how to build a checklist your clients will use, and a template to start from.</p>

<h2>What makes a checklist client-friendly</h2>
<ul class="traits">
<li><b>It's specific.</b> Each line names one document, one account and one period. "Bank statements" is a category. "Operating checking ••1182, November" is a task.</li>
<li><b>It's short.</b> Include what you need for the monthly close, not everything you might ever want. A long list feels like homework. You can keep one-time items, like 1099s, for the month they apply.</li>
<li><b>It has dates.</b> Each line has a due day, so the client knows what matters now.</li>
<li><b>The client can see it.</b> If only your team sees the checklist, the client is relying on reminders. Put it somewhere the client can open any time.</li>
<li><b>It shows progress.</b> The client should be able to tell what's been received, what's been accepted, and what was sent back, without asking.</li>
<li><b>It explains problems.</b> When something is wrong, the note should sit next to the item: "pages 3–4 are missing," not a separate email the client has to match up.</li>
<li><b>It's easy to act on.</b> The way to send a document should be right next to the line that asks for it.</li>
<li><b>It doesn't change every month.</b> A steady list becomes a habit.</li>
</ul>

<h2>A starter template</h2>
<p>Adjust this for each client. Not every client needs every line.</p>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>Account / detail</th><th>Frequency</th><th>Due day</th></tr></thead>
<tbody>
<tr><td>Bank statement</td><td>Operating checking, last 4 digits</td><td>Monthly</td><td>10th</td></tr>
<tr><td>Bank statement</td><td>Savings or second account, if any</td><td>Monthly</td><td>10th</td></tr>
<tr><td>Credit card statement</td><td>Each business card, last 4 digits</td><td>Monthly</td><td>10th</td></tr>
<tr><td>Loan statement</td><td>Each loan or line of credit</td><td>Monthly</td><td>10th</td></tr>
<tr><td>Payroll register and tax summary</td><td>Payroll provider</td><td>Per pay period or monthly</td><td>10th</td></tr>
<tr><td>Merchant / POS sales summary</td><td>POS or card processor</td><td>Weekly or monthly</td><td>5th</td></tr>
<tr><td>Sales tax report</td><td>State filing</td><td>Monthly or quarterly</td><td>20th</td></tr>
<tr><td>Vendor statements</td><td>Key vendors, if reconciled</td><td>Monthly</td><td>15th</td></tr>
<tr><td>1099 details</td><td>Contractors, when applicable</td><td>Yearly</td><td>January</td></tr>
</tbody></table></div>
<p>The due days above are only a starting point. Pick the ones that fit how your firm works.</p>

<h2>A simple monthly rhythm</h2>
<ol>
<li><b>Set it up once.</b> Build the list for each client. Similar clients can share a starting list.</li>
<li><b>Open the month.</b> At the start of the month, the client should see last month's list, with due days.</li>
<li><b>Collect as it comes in.</b> Clients send items as they're ready. Check each file when it arrives.</li>
<li><b>Follow up narrowly.</b> After the due day, remind clients only about what's still open.</li>
<li><b>Review and send back.</b> Accept what's right. Send back what's wrong, with a note on the item.</li>
<li><b>Close and deliver.</b> Close the month, lock the documents, and post the reports where the client can find them.</li>
</ol>

<h2>Common reasons clients don't follow a checklist</h2>
<ul>
<li>They can't find it. It was attached to an email weeks ago.</li>
<li>They can't log in. The password is forgotten, and the reset is a hassle.</li>
<li>They don't know what's left. They sent some items and assume they're done.</li>
<li>They don't know something was wrong. A file was rejected, but the message got lost.</li>
<li>It's hard to send from where they are. They're on a phone, away from the office.</li>
</ul>
<p>Each of these has a fix that doesn't depend on software: resend the list as a link, make login easy, show status, put notes next to items, and accept uploads from a phone.</p>

<h2>Where CloseBook fits</h2>
<p>CloseBook is the version of this checklist that I built. The firm and each client share one checklist per month. The firm sets it up once, with a due day for each item, and it repeats. Clients see one to-do list across every business they own, with an upload button on each line, and it works on a phone. When the firm accepts an item, it comes off the client's list. When the firm sends something back, the note shows on that line. Clients sign in with a one-time code, and it's always free for them.</p>
<p>Email-in and automatic bank, POS and payroll pulls are marked early access and are rolling out with founding firms.</p>
<p>More on the chase itself: <a href="/blog/stop-chasing-clients-for-bank-statements/">how to stop chasing clients for bank statements</a>.</p>
"""
 },
]

HEAD = """<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="canonical" href="{url}">
<meta name="description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{ogtype}"><meta property="og:title" content="{ogtitle}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="CloseBook">
<meta property="og:image" content="{site}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="CloseBook by TechyChef — monthly close portal for CPAs and their clients">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{ogtitle}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{site}/og.png">
<link rel="alternate" type="application/rss+xml" title="CloseBook blog" href="{site}/blog/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
{jsonld}
<style>
/* Same system as the sales page and tour: black and white plus one mint field; Space Grotesk headlines, Inter text. */
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#0e0f0f);--ink:light-dark(#111312,#f1f2f1);--mut:light-dark(#59605c,#9aa19e);--line:light-dark(#e3e7e4,#262928);--soft:light-dark(#f4f7f5,#161817);--mint:#b8f5d0;--mintd:light-dark(#0f6b3d,#b8f5d0);--blue:light-dark(#1f5fbf,#8ab4ff)}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.7 Inter,system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3{{font-family:"Space Grotesk",Inter,sans-serif;line-height:1.12;margin:0;text-wrap:balance}}
a{{color:inherit}}a:focus-visible{{outline:2px solid var(--blue);outline-offset:3px}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 max(5vw,16px)}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 22px;border-radius:12px;text-decoration:none;border:1px solid var(--ink);background:var(--bg);color:var(--ink);font:600 16px Inter,sans-serif}}
.btn.pri{{background:var(--ink);color:var(--bg)}}
nav{{position:sticky;top:0;z-index:9;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}}
nav .wrap{{display:flex;align-items:center;gap:20px;min-height:68px}}
.logo{{display:flex;gap:10px;align-items:center;font:700 21px "Space Grotesk",sans-serif;text-decoration:none}}
.logo i{{width:30px;height:30px;border-radius:8px;background:var(--mint);color:#111;display:grid;place-items:center;font-style:normal;font-size:16px}}
.logo small{{font:500 13px Inter;color:var(--mut)}}
.links{{display:flex;gap:22px;margin-left:auto;font-size:15px;font-weight:500}}.links a{{text-decoration:none;color:var(--mut)}}.links a:hover,.links a[aria-current]{{color:var(--ink)}}
nav .btn{{min-height:42px;padding:0 16px;font-size:15px}}
.kicker{{font-weight:600;color:var(--mintd);margin-bottom:12px;font-size:15px}}
.meta{{color:var(--mut);font-size:15px}}
.post{{max-width:720px;margin:0 auto;padding:clamp(40px,6vw,72px) 0 24px}}
.post h1{{font-size:clamp(34px,4.6vw,50px);letter-spacing:-.02em;margin-bottom:16px}}
.post .meta{{margin-bottom:36px}}
.post h2{{font-size:clamp(24px,2.6vw,30px);margin:44px 0 12px}}
.post p{{margin:0 0 18px}}
.post ul,.post ol{{margin:0 0 20px;padding-left:24px}}.post li{{margin-bottom:10px}}
.post a{{color:var(--mintd);text-underline-offset:3px}}
.tbl{{overflow-x:auto;margin:8px 0 18px;border:1px solid var(--line);border-radius:12px}}
table{{border-collapse:collapse;width:100%;font-size:16px;min-width:560px}}
th,td{{text-align:left;padding:11px 14px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{background:var(--soft);font-weight:600}}tr:last-child td{{border-bottom:0}}
.cta{{background:var(--mint);color:#111;border-radius:24px;padding:clamp(24px,4vw,40px);margin:48px 0 0}}
.cta h2{{margin:0 0 10px;font-size:28px}}.cta p{{margin:0 0 18px}}.cta a{{color:#111}}
.cta .btn{{border-color:#111;color:#111;background:transparent}}.cta .btn.pri{{background:#111;color:#fff}}
.ctas{{display:flex;gap:10px;flex-wrap:wrap}}
.author{{display:flex;gap:14px;align-items:center;border-top:1px solid var(--line);margin-top:48px;padding-top:24px;font-size:16px;color:var(--mut)}}
.author b{{color:var(--ink)}}
.list{{max-width:820px;margin:0 auto;padding:clamp(40px,6vw,80px) 0 40px}}
.list h1{{font-size:clamp(38px,5vw,56px);letter-spacing:-.02em}}
.list>p{{color:var(--mut);font-size:19px;margin:16px 0 40px}}
.card{{display:block;text-decoration:none;border-top:1px solid var(--line);padding:28px 0}}
.card h2{{font-size:clamp(24px,2.8vw,32px);margin:6px 0 10px}}.card:hover h2{{text-decoration:underline;text-underline-offset:4px}}
.card p{{margin:0;color:var(--mut)}}
footer{{padding:36px 0 48px;color:var(--mut);font-size:14px;border-top:1px solid var(--line);margin-top:56px}}footer .wrap{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}}
@media(max-width:900px){{.links{{display:none}}nav .btn{{margin-left:auto}}}}
@media(max-width:600px){{.logo small{{display:none}}body{{font-size:17px}}}}
</style></head><body>
<nav><div class="wrap">
  <a class="logo" href="/"><i>✓</i><span>CloseBook <small>by TechyChef</small></span></a>
  <div class="links"><a href="/#how">How it works</a><a href="/tour/">Tour</a><a href="/#pricing">Pricing</a><a href="/blog/" aria-current="page">Blog</a></div>
  <a class="btn pri" href="/#start">Get early access</a>
</div></nav>
"""

FOOT = """<footer><div class="wrap"><span>© 2026 CloseBook by TechyChef · closebookhq.com</span><span><a href="/">Home</a> · <a href="/tour/">Tour</a> · <a href="/blog/">Blog</a> · <a href="/#pricing">Pricing</a> · <a href="/#faq">FAQ</a></span></div></footer>
</body></html>
"""

def nice(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"

def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")

for p in POSTS:
    url = f"{SITE}/blog/{p['slug']}/"
    jsonld = ld({
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": p["title"], "description": p["description"],
        "datePublished": p["date"], "dateModified": p["date"],
        "author": {"@type": "Person", "name": AUTHOR},
        "publisher": {"@type": "Organization", "name": "CloseBook", "url": SITE},
        "mainEntityOfPage": url,
    })
    page = HEAD.format(title=html.escape(p["seo_title"]), url=url, desc=html.escape(p["description"]),
                       ogtype="article", ogtitle=html.escape(p["title"]), site=SITE, jsonld=jsonld)
    page += f"""<main class="wrap"><article class="post">
  <div class="kicker"><a href="/blog/" style="text-decoration:none;color:inherit">CloseBook blog</a></div>
  <h1>{html.escape(p['title'])}</h1>
  <p class="meta">By {AUTHOR} · <time datetime="{p['date']}">{nice(p['date'])}</time> · {p['minutes']} min read</p>
{p['body']}
{CTA}
  <div class="author"><span><b>{AUTHOR}</b> has run restaurants for 39 years, including Chef Tony's Fresh Seafood in Rockville, MD. He built CloseBook after years of sending monthly statements to his own CPA.</span></div>
</article></main>
"""
    write(ROOT / "blog" / p["slug"] / "index.html", page + FOOT)

# Index
url = f"{SITE}/blog/"
jsonld = ld({"@context": "https://schema.org", "@type": "Blog", "name": "CloseBook blog", "url": url,
             "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/blog/{p['slug']}/", "datePublished": p["date"]} for p in POSTS]})
idx = HEAD.format(title="CloseBook blog: month-end close and client documents", url=url,
                  desc="Practical guides for accounting firms on collecting client documents, month-end close checklists and getting statements on time.",
                  ogtype="website", ogtitle="CloseBook blog", site=SITE, jsonld=jsonld)
idx += """<main class="wrap"><div class="list">
  <div class="kicker">CloseBook blog</div>
  <h1>Closing the month, from both sides of the desk.</h1>
  <p>Practical guides for accounting firms on getting client documents on time, written by a restaurant owner who has been the client.</p>
"""
for p in POSTS:
    idx += f"""  <a class="card" href="/blog/{p['slug']}/"><span class="meta"><time datetime="{p['date']}">{nice(p['date'])}</time> · {p['minutes']} min read</span><h2>{html.escape(p['title'])}</h2><p>{html.escape(p['description'])}</p></a>
"""
idx += "</div></main>\n"
write(ROOT / "blog" / "index.html", idx + FOOT)

# RSS
items = "".join(f"<item><title>{html.escape(p['title'])}</title><link>{SITE}/blog/{p['slug']}/</link><guid>{SITE}/blog/{p['slug']}/</guid><description>{html.escape(p['description'])}</description><pubDate>{__import__('email.utils').utils.format_datetime(__import__('datetime').datetime.fromisoformat(p['date']+'T09:00:00-05:00'))}</pubDate></item>" for p in POSTS)
write(ROOT / "blog" / "feed.xml", f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>CloseBook blog</title><link>{SITE}/blog/</link><description>Month-end close and client document guides for accounting firms.</description>{items}</channel></rss>\n')

# Sitemap + robots
urls = [f"{SITE}/", f"{SITE}/tour/", f"{SITE}/blog/"] + [f"{SITE}/blog/{p['slug']}/" for p in POSTS]
last = max(p["date"] for p in POSTS)
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>{last}</lastmod></url>\n" for u in urls) + "</urlset>\n"
write(ROOT / "sitemap.xml", sm)
write(ROOT / "robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(POSTS), "posts")
