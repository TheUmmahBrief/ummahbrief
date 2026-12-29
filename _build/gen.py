"""Generates the redesigned Ummah Brief site pages (all except the Rizq Code sales page)."""
import os, sys

SITE = sys.argv[1]

# EDIT POINT: True from early January to Eid al-Fitr. Shows the Ramadan Money Pack in the menu and on the homepage.
# Version 14: the pack opens Monday 25 January 2027. Turn this on that day, and off at Eid.
RAMADAN_SEASON = False
# Version 14: the newsletter and the Briefs come first. These pages are finished but parked, so they are not written
# and nothing links to them: the family book, Letters first, the Circle and partners. True brings them all back.
PARKED_ON = False
PARKED = ("family-book/index.html", "letters-first/index.html", "circle/index.html", "partners/index.html")
# THE NEWSLETTER FORM. Paste the embed code from beehiiv (Audience, Subscribe forms) between the quotes.
# While it is empty, sign-ups go to Formspree, which stops at 50 a month on its free plan. Set this before any push.
NEWSLETTER_EMBED = """"""
# The public address of a reader's own invitation link page in beehiiv, once the referral programme is on. Empty hides it.
REFERRAL_URL = ""
# The free children's Giving Journal (PDF). Empty until the scholar has checked it. Then "../../30-mornings/giving-journal.pdf".
JOURNAL_URL = ""
# The tick box on the free guide and Riba Check forms. A tick arrives in Formspree (later Systeme) as notify = this name,
# which puts the person on that offer's waiting list (journey E). Change it when the next Brief is the one coming.
TICK_OFFER = "the Riba Exit Brief"
# The free five-minute audio sample on /guide/thanks/. Leave empty until the clip exists, then paste its address
# (for example "../../audio/riba-exit-sample.mp3"). The card appears only when this is set.
SAMPLE_URL = ""

# The shelf, in the order the Briefs come out. Money is one part of it, not all of it.
BRIEFS = [
    ("01", "The Riba Exit Brief", "A clear order of steps for leaving interest-bearing debt.", "#C92F3A", "#FFFFFF", "ربا"),
    ("02", "The Anger Brief", "What to do in the moment before you say the thing you regret.", "#0F4C5C", "#FFFFFF", "حلم"),
    ("03", "The Raising Children Brief", "Teach contentment, giving and good character at home.", "#2F7FD1", "#FFFFFF", "تربية"),
    ("04", "The Wasiyyah Brief", "Get your Islamic will started this week.", "#5B2A6E", "#FFFFFF", "وصية"),
    ("05", "The Worry Brief", "Steady steps for when you cannot stop worrying about provision.", "#8CCBE6", "#0E1630", "توكل"),
    ("06", "The Family Ties Brief", "Take the first step back to a relative you no longer speak to.", "#5F6F1E", "#FFFFFF", "صلة"),
    ("07", "The Marriage Money Brief", "Talk about money with your spouse without a fight.", "#D9577B", "#FFFFFF", "زواج"),
    ("08", "The Grief Brief", "What helps in the first weeks after losing someone you love.", "#3B3F73", "#FFFFFF", "صبر"),
    ("09", "The Parents Brief", "Care for ageing parents with kindness, and without losing yourself.", "#8A3B4A", "#FFFFFF", "بر"),
    ("10", "The Tongue Brief", "Seven days of leaving gossip and slander behind.", "#C9CED8", "#0E1630", "لسان"),
    ("11", "The Zakat Brief", "Work out your zakat correctly in one sitting.", "#F2B632", "#0E1630", "زكاة"),
    ("12", "The Halal Investing Brief", "Know what to check before you put money anywhere.", "#17837C", "#FFFFFF", "حلال"),
]
# Library: off until the two printed books are submitted for Ramadan 2028 (November 2027). Their back covers print
# ummahbrief.com/bonus, so turn it on before they are on sale. Sponsors: off until the list reaches 5,000.
LIBRARY_ON = False
# The family book. Empty until orders open: the form takes names for the first ten families.
# On opening day paste the Systeme order form address here, then run this script.
FAMILY_BOOK_URL = ""
SPONSOR_ON = False


def base_css(root):
    return """
@font-face { font-family: 'Bricolage Grotesque'; src: url('%(r)sfonts/bricolage-grotesque.woff2') format('woff2'); font-weight: 200 800; font-display: swap; }
@font-face { font-family: 'Newsreader'; src: url('%(r)sfonts/newsreader.woff2') format('woff2'); font-weight: 200 800; font-display: swap; }
@font-face { font-family: 'Amiri Words'; src: url('%(r)sfonts/amiri-words.woff2') format('woff2'); font-display: block; }
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --navy: #0F1B3D; --deep: #0A1330; --chalk: #F3F5F8; --white: #FFFFFF;
  --ink: #0E1630; --slate: #4A5672; --rule: rgba(14,22,48,0.16);
  --action: #F26B21; --action-hi: #FF8440; --mark: #FFE066;
  --on-navy: #D4DBEC; --on-navy-dim: #9BA7C4;
  --display: 'Bricolage Grotesque', 'Arial Narrow', Arial, sans-serif;
  --text: 'Newsreader', Georgia, 'Times New Roman', serif;
}
html { scroll-behavior: smooth; -webkit-text-size-adjust: 100%%; }
body { font-family: var(--text); font-size: 19px; line-height: 1.6; background: var(--chalk); color: var(--ink); overflow-x: hidden; -webkit-font-smoothing: antialiased; }
a { color: inherit; }
img { max-width: 100%%; display: block; }
h1, h2, h3 { font-family: var(--display); font-weight: 800; letter-spacing: -0.03em; line-height: 1.02; text-wrap: balance; }
h2 { font-size: clamp(32px, 6.4vw, 56px); margin-bottom: 18px; }
h3 { font-size: 22px; letter-spacing: -0.015em; line-height: 1.2; }
p { max-width: 36em; }
.wrap { max-width: 1120px; margin: 0 auto; padding: 0 22px; }
.ui { font-family: var(--display); }
:focus-visible { outline: 3px solid var(--action); outline-offset: 3px; border-radius: 4px; }
section { padding: 76px 0; }
.navy { background: var(--navy); color: var(--white); }
.navy p { color: var(--on-navy); }
.white { background: var(--white); }
.lede { font-size: clamp(20px, 2.6vw, 23px); line-height: 1.5; color: var(--slate); }
.navy .lede { color: var(--on-navy); }
.small { font-family: var(--display); font-size: 14.5px; font-weight: 500; color: var(--slate); line-height: 1.5; }
.navy .small { color: var(--on-navy-dim); }

/* buttons: orange is used for the main action and nothing else */
.btn { display: inline-block; font-family: var(--display); font-weight: 700; font-size: 17px; letter-spacing: -0.005em; text-decoration: none; text-align: center; cursor: pointer; border: 2px solid transparent; border-radius: 12px; padding: 15px 26px; transition: background .15s, transform .15s, border-color .15s; }
.btn-act { background: var(--action); color: var(--ink); }
.btn-act:hover { background: var(--action-hi); transform: translateY(-2px); }
.btn-line { background: transparent; color: var(--ink); border-color: var(--ink); }
.btn-line:hover { background: var(--ink); color: var(--white); }
.navy .btn-line { color: var(--white); border-color: rgba(255,255,255,0.7); }
.navy .btn-line:hover { background: var(--white); color: var(--navy); }
.btn-sm { font-size: 15px; padding: 9px 16px; border-radius: 10px; }
.btn-block { display: block; width: 100%%; }
.link { font-family: var(--display); font-weight: 600; font-size: 16px; text-underline-offset: 4px; text-decoration-thickness: 2px; }

/* nav */
.nav { position: sticky; top: 0; z-index: 50; background: var(--navy); color: var(--white); }
.nav-in { display: flex; align-items: center; justify-content: space-between; gap: 14px; height: 62px; }
.wordmark { font-family: var(--display); font-weight: 800; font-size: 21px; letter-spacing: -0.03em; text-decoration: none; white-space: nowrap; }
.wordmark { display: inline-flex; align-items: center; }
.mark { width: 32px; height: 32px; margin-right: 10px; border-radius: 50%%; flex: none; }
.foot .mark { width: 40px; height: 40px; }
.nav .btn { white-space: nowrap; }
@media (max-width: 440px) { .nav-in { gap: 8px; } .nav-right { gap: 7px; } .wordmark { font-size: 16.5px; } .mark { width: 28px; height: 28px; margin-right: 8px; } .nav .btn-sm { font-size: 14px; } .nav .btn-sm { padding: 8px 10px; } .menu summary { padding: 8px 10px; font-size: 14px; } }
.nav-links { display: flex; align-items: center; gap: 26px; }
.nav-links a.t { font-family: var(--display); font-weight: 600; font-size: 15.5px; text-decoration: none; color: var(--on-navy); }
.nav-links a.t:hover { color: var(--white); }
.nav-right { display: flex; align-items: center; gap: 10px; }
.menu { display: none; position: relative; }
.menu summary { list-style: none; cursor: pointer; font-family: var(--display); font-weight: 700; font-size: 15px; padding: 9px 14px; border: 2px solid rgba(255,255,255,0.45); border-radius: 10px; }
.menu summary::-webkit-details-marker { display: none; }
.menu[open] summary { background: var(--white); color: var(--navy); border-color: var(--white); }
.menu-list { position: absolute; right: 0; top: calc(100%% + 10px); width: min(78vw, 290px); background: var(--white); color: var(--ink); border-radius: 14px; padding: 8px; box-shadow: 0 24px 60px rgba(4,9,26,0.45); }
.menu-list a { display: block; font-family: var(--display); font-weight: 700; font-size: 18px; text-decoration: none; padding: 13px 14px; border-radius: 9px; }
.menu-list a:hover, .menu-list a:focus-visible { background: var(--chalk); }
@media (max-width: 820px) { .nav-links a.t { display: none; } .menu { display: block; } }

/* forms */
.row-form { display: flex; flex-wrap: wrap; gap: 10px; max-width: 540px; }
.row-form .tick { flex-basis: 100%%; display: grid; grid-template-columns: 24px 1fr; gap: 10px; align-items: start; font-size: 16.5px; line-height: 1.4; margin-top: 4px; cursor: pointer; }
.row-form .tick input { width: 20px; height: 20px; margin-top: 2px; accent-color: #F26B21; }
.row-form input[type=email] { flex: 1; min-width: 0; font-family: var(--display); font-size: 17px; color: var(--ink); background: var(--white); border: 2px solid var(--ink); border-radius: 12px; padding: 14px 16px; }
.navy .row-form input[type=email] { border-color: var(--white); }
.row-form input:focus { outline: 3px solid var(--action); outline-offset: 2px; }
.ok { display: none; max-width: 540px; font-family: var(--display); font-weight: 600; font-size: 17px; background: var(--mark); color: var(--ink); border-radius: 12px; padding: 16px 18px; }
@media (max-width: 560px) { .row-form { flex-direction: column; } }

/* sleeves: the square covers of the Briefs */
.sleeve { position: relative; display: flex; flex-direction: column; justify-content: space-between; aspect-ratio: 1; border-radius: 6px; padding: 16px; text-decoration: none; background: var(--c); color: var(--t); box-shadow: 0 14px 30px rgba(4,9,26,0.28); }
.sleeve .no { font-family: var(--display); font-weight: 700; font-size: 14px; letter-spacing: 0.02em; opacity: 0.92; display: flex; justify-content: space-between; align-items: center; }
.sleeve .ar { position: absolute; right: 16px; top: 36px; font-family: 'Amiri Words', serif; font-size: clamp(30px, 3.1vw, 42px); line-height: 1.25; direction: rtl; }
.sleeve .ti { font-family: var(--display); font-weight: 800; font-size: clamp(21px, 2.3vw, 27px); line-height: 0.98; letter-spacing: -0.035em; }
.sleeve .play { width: 26px; height: 26px; border-radius: 50%%; border: 2px solid currentColor; position: relative; }
.sleeve .soon { font-size: 12px; font-weight: 700; border: 1.5px solid currentColor; border-radius: 40px; padding: 1px 9px; }
.sleeve .play::after { content: ''; position: absolute; left: 9px; top: 6px; border-left: 8px solid currentColor; border-top: 5px solid transparent; border-bottom: 5px solid transparent; }

/* highlighter: the yellow marker draws across the words when they scroll into view */
mark.hl { background: linear-gradient(var(--mark), var(--mark)) no-repeat 0 0 / 100%% 100%%; }
.js mark.hl { background-size: 0%% 100%%; transition: background-size .9s cubic-bezier(.2,.7,.2,1) .2s; }
.js mark.hl.on { background-size: 100%% 100%%; }

/* footer */
footer { background: var(--deep); color: var(--on-navy-dim); padding: 46px 0 104px; }
.foot { display: flex; justify-content: space-between; gap: 30px; flex-wrap: wrap; }
.foot .wordmark { color: var(--white); font-size: 24px; }
.foot-links { display: flex; flex-wrap: wrap; gap: 10px 24px; max-width: 560px; }
.foot-links a { font-family: var(--display); font-weight: 600; font-size: 15.5px; color: var(--on-navy); text-decoration: none; }
.foot-links a:hover { color: var(--white); text-decoration: underline; }
.legal { margin-top: 30px; padding-top: 20px; border-top: 1px solid rgba(255,255,255,0.12); font-family: var(--display); font-size: 14px; line-height: 1.6; }
.legal p { max-width: none; }

/* sticky phone button */
.sticky { position: fixed; left: 0; right: 0; bottom: 0; z-index: 60; background: var(--deep); padding: 10px 14px calc(10px + env(safe-area-inset-bottom)); transform: translateY(110%%); transition: transform .25s ease; }
.sticky.show { transform: translateY(0); }
@media (min-width: 821px) { .sticky { display: none; } footer { padding-bottom: 46px; } }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } .btn, .sticky, .sleeve { transition: none !important; animation: none !important; } .js mark.hl { transition: none; background-size: 100%% 100%%; } }
""" % {"r": root}


def head(root, title, desc, url, extra_css):
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#0F1B3D">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:type" content="website">
<meta property="og:url" content="%(url)s">
<meta property="og:image" content="https://ummahbrief.com/share.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/favicon-32x32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="%(r)sfonts/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>
<style>%(css)s%(extra)s</style>
</head>
<body>
""" % {"title": title, "desc": desc, "url": url, "r": root, "css": base_css(root), "extra": extra_css}


def nav(root, cta_html):
    links = [("The 30 mornings", root + "30-mornings/"), ("Audio Briefs", root + "#briefs"), ("Free guide", root + "guide/"), ("Mediation", root + "mediation/")]
    if PARKED_ON:
        links += [("Family book", root + "family-book/"), ("The Circle", root + "circle/")]
    if RAMADAN_SEASON:
        links.insert(2, ("Ramadan pack", root + "ramadan/"))
    t = "".join('<a class="t" href="%s">%s</a>' % (h, n) for n, h in links)
    m = "".join('<a href="%s">%s</a>' % (h, n) for n, h in links)
    return """<nav class="nav"><div class="wrap nav-in">
  <a class="wordmark" href="%(home)s"><img class="mark" src="%(r)sbrand/logo-96.png" alt="" width="32" height="32">The Ummah Brief</a>
  <div class="nav-links">%(t)s</div>
  <div class="nav-right">
    %(cta)s
    <details class="menu"><summary>Menu</summary><div class="menu-list">%(m)s</div></details>
  </div>
</div></nav>
""" % {"home": root or "./", "t": t, "m": m, "cta": cta_html, "r": root}


def footer(root):
    return """<footer><div class="wrap">
  <div class="foot">
    <a class="wordmark" href="%(home)s"><img class="mark" src="%(r)sbrand/logo-96.png" alt="" width="32" height="32">The Ummah Brief</a>
    <div class="foot-links">
      <a href="%(r)s#newsletter">Newsletter</a><a href="%(r)s30-mornings/">The 30 mornings</a><a href="%(r)s30-mornings/voices/">Share your morning</a><a href="%(r)sground/">Send us news</a><a href="%(r)s#briefs">Audio Briefs</a><a href="%(r)srizq-code/">The Rizq Code</a><a href="%(r)sguide/">Free guide</a><a href="%(r)sriba-check/">Riba Check</a><a href="%(r)sledger/">The Ledger</a><a href="%(r)smediation/">Mediation</a><a href="https://instagram.com/the_ummah_brief" rel="noopener">Instagram</a>%(pack)s%(parked)s%(lib)s%(spon)s<a href="mailto:salaam@ummahbrief.com">Contact</a><a href="%(r)sprivacy/">Privacy</a><a href="%(r)sterms/">Terms and refunds</a>
    </div>
  </div>
  <div class="legal"><p>One Ummah. One Pulse. One Purpose.</p><p>&copy; 2027 The Ummah Brief. Everything here is general education. It is not personal financial advice, not therapy and not a fatwa.</p></div>
</div></footer>
""" % {"r": root, "home": root or "./",
       "pack": '<a href="%sramadan/">The Ramadan Money Pack</a>' % root if RAMADAN_SEASON else "",
       "parked": ('<a href="%sfamily-book/">The family book</a><a href="%sletters-first/">Letters first</a><a href="%scircle/">The Rizq Circle</a><a href="%spartners/">Become a partner</a>' % (root, root, root, root)) if PARKED_ON else "",
       "lib": '<a href="%slibrary/">The Library</a>' % root if LIBRARY_ON else "",
       "spon": '<a href="%ssponsor/">Sponsor the newsletter</a>' % root if SPONSOR_ON else ""}


FORM_JS = """
// Sends a form without leaving the page, then shows its confirmation message.
document.querySelectorAll('form[data-ok]').forEach(function (form) {
  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    var btn = form.querySelector('button[type="submit"]'); var label = btn.textContent;
    btn.textContent = 'Sending...'; btn.disabled = true;
    try {
      var res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } });
      if (res.ok) {
        try { localStorage.setItem('ub_on_list', '1'); } catch (x) {}
        if (form.dataset.next) { window.location.href = form.dataset.next; return; }
        form.style.display = 'none'; document.querySelector(form.dataset.ok).style.display = 'block'; return;
      }
    } catch (err) {}
    btn.textContent = 'That did not send. Try again'; btn.disabled = false;
    setTimeout(function () { btn.textContent = label; }, 4000);
  });
});
// Highlighter: draw the yellow marker when the words come into view.
(function () {
  var marks = document.querySelectorAll('mark.hl');
  if (!marks.length || !('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('js');
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('on'); io.unobserve(en.target); } });
  }, { threshold: 0.9, rootMargin: '0px 0px -12% 0px' });
  marks.forEach(function (m) { io.observe(m); });
})();
// Close the phone menu after a link is tapped.
document.querySelectorAll('.menu-list a').forEach(function (a) { a.addEventListener('click', function () { a.closest('details').removeAttribute('open'); }); });
"""


def sticky_js(hide_at):
    return """
(function () {
  var bar = document.getElementById('sticky'), hero = document.getElementById('top'), stop = document.querySelector('%s');
  function update() {
    var past = hero.getBoundingClientRect().bottom < 0;
    var r = stop.getBoundingClientRect(); var at = r.top < window.innerHeight && r.bottom > 0;
    bar.classList.toggle('show', past && !at);
  }
  window.addEventListener('scroll', update, { passive: true }); update();
})();
""" % hide_at


def news_form(root, where, light=False):
    """The one newsletter form. Every page uses it, so the beehiiv embed is pasted once, at the top of this file."""
    if NEWSLETTER_EMBED.strip():
        return '<div class="embed">%s</div>' % NEWSLETTER_EMBED
    return """<form class="row-form" data-ok="#ok-%(w)s" data-next="%(r)s30-mornings/welcome/" action="https://formspree.io/f/xnjyanyb" method="POST">
      <input type="email" name="email" placeholder="Your email address" aria-label="Your email address" autocomplete="email" required>
      <input type="hidden" name="source" value="newsletter (%(w)s)">
      <button class="btn btn-act" type="submit">Join free</button>
    </form>
    <div class="ok" id="ok-%(w)s" role="status">You are in. Look out for us on Friday, insha'Allah.</div>""" % {"w": where, "r": root}


def write(path, html):
    if (path in PARKED and not PARKED_ON) or (path == "ramadan/index.html" and not RAMADAN_SEASON):
        return
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(html)


# ───────────────────────── THE 30 MORNINGS (shared parts) ─────────────────────────
# Keep this list the same as the calendar in the plan. A place may change when a better voice arrives.
MORNINGS = ["Cape Town", "Cairo", "Al-Nuba", "Istanbul", "Kuala Lumpur", "Srinagar", "Sarajevo", "Inuvik", "Fes", "Makkah",
            "Kano", "Dhaka", "Dakar", "London", "Samarkand", "Damascus", "Chicago", "Zanzibar", "Banda Aceh", "Gaza",
            "Madinah", "Lahore", "Sydney", "Harar", "São Paulo", "Malappuram", "Hargeisa", "A first Ramadan", "Jerusalem", "Your city"]
SKY = ["#22305F", "#2B3767", "#37406F", "#454A76", "#56557C", "#6A6080", "#806B82", "#A5838B", "#B0837D", "#C78F76",
       "#DB9C6E", "#EAAA67", "#F4B963", "#FAC965", "#FED96C"]


def morning_grid():
    out = ""
    for i, place in enumerate(MORNINGS):
        c = SKY[i // 2]
        out += '<li style="--s:%s;--i:%s"><b>%d</b><span>%s</span></li>' % (c, "#FFFFFF" if i < 14 else "#0E1630", i + 1, place)
    return '<ol class="sky" aria-label="The thirty places">%s</ol>' % out


MORNING_CSS = """
.sky { list-style: none; display: grid; grid-template-columns: repeat(6, 1fr); gap: 0; border-radius: 16px; overflow: hidden; margin-top: 34px; }
.sky li { background: var(--s); color: var(--i); padding: 14px 14px 16px; min-height: 92px; display: flex; flex-direction: column; justify-content: space-between; font-family: var(--display); }
.sky b { font-weight: 800; font-size: 26px; letter-spacing: -0.04em; line-height: 1; }
.sky span { font-weight: 600; font-size: 15.5px; line-height: 1.15; }
@media (max-width: 760px) { .sky { grid-template-columns: repeat(3, 1fr); } .sky li { min-height: 78px; padding: 11px 11px 12px; } .sky b { font-size: 21px; } .sky span { font-size: 14px; } }
.embed { max-width: 560px; }
"""
MORNINGS_HOME = """<section class="white" id="mornings">
  <div class="wrap">
    <h2>Thirty mornings. One ummah.</h2>
    <p class="lede">This Ramadan, wake up in a different place every day. A short story, one dua, and one question for your table at iftar. Thirty mornings, free.</p>
    %s
    <p style="margin-top:28px;display:flex;flex-wrap:wrap;gap:16px 24px;align-items:center;max-width:none"><a class="btn btn-act" href="30-mornings/">See the 30 mornings</a><a class="link" href="30-mornings/voices/">Or tell us about yours</a></p>
  </div>
</section>
""" % morning_grid()

# ───────────────────────── HOMEPAGE ─────────────────────────
home_css = """
.hero { padding: 54px 0 170px; }
.hero h1 { font-size: clamp(46px, 11.2vw, 112px); line-height: 0.93; letter-spacing: -0.045em; max-width: 10.5em; text-wrap: balance; }
.hero h1 span { display: block; }
.hero .lede { max-width: 30em; margin: 26px 0 30px; }
.hero-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 16px 24px; }
.hero .btn-act { font-size: 19px; padding: 18px 32px; }
.hero .link { color: var(--white); }
.hero .small { margin-top: 22px; }

.shelf-sec { padding: 76px 0; }
.shelf { display: grid; grid-template-columns: repeat(6, 1fr); gap: 14px; margin-top: 34px; }
.hero.home { padding: 60px 0 72px; }
.hero.home h1 { font-size: clamp(44px, 9.4vw, 98px); max-width: 9.4em; }
.hero.home .row-form input[type=email] { padding: 17px 18px; }
.briefs-top { max-width: 780px; }
.big3 { font-size: clamp(25px, 4vw, 34px); line-height: 1.08; letter-spacing: -0.03em; margin-bottom: 14px; }
.shelf .sleeve { transition: transform .18s ease; animation: rise .7s cubic-bezier(.2,.8,.2,1) both; }
.shelf .sleeve:nth-child(2) { animation-delay: .06s; } .shelf .sleeve:nth-child(3) { animation-delay: .12s; }
.shelf .sleeve:nth-child(4) { animation-delay: .18s; } .shelf .sleeve:nth-child(5) { animation-delay: .24s; } .shelf .sleeve:nth-child(6) { animation-delay: .30s; }
.shelf a.sleeve:hover { transform: translateY(-8px) rotate(-1.5deg); }
.shelf a.sleeve { cursor: pointer; }
@keyframes rise { from { opacity: 0; transform: translateY(46px); } to { opacity: 1; transform: none; } }
@media (max-width: 980px) {
  .shelf { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; gap: 12px; margin-left: -22px; margin-right: -22px; padding: 0 22px 26px; scrollbar-width: none; }
  .shelf::-webkit-scrollbar { display: none; }
  .shelf .sleeve { flex: 0 0 min(58vw, 230px); scroll-snap-align: center; }
  .shelf .sleeve .ti { font-size: 27px; } .shelf .sleeve .ar { font-size: 60px; top: 48px; right: 18px; }
}
.briefs-intro { display: grid; grid-template-columns: 1.1fr 0.9fr; gap: 56px; align-items: start; margin-top: 56px; }
.first-out { background: var(--white); border: 2px solid var(--ink); border-radius: 16px; padding: 26px; scroll-margin-top: 84px; border-top: 10px solid var(--pick, #C92F3A); }
.first-out h3 { font-size: 27px; letter-spacing: -0.03em; line-height: 1.05; margin-bottom: 8px; }
.first-out p { font-size: 17.5px; color: var(--slate); margin-bottom: 18px; }
.facts { font-family: var(--display); font-weight: 600; font-size: 15px; color: var(--ink); margin-bottom: 18px; }
@media (max-width: 860px) { .briefs-intro { grid-template-columns: 1fr; gap: 30px; margin-top: 26px; } }

.ledger { border-top: 3px solid var(--ink); margin: 34px 0 30px; max-width: 760px; }
.ledger div { display: grid; grid-template-columns: 110px 1fr; gap: 18px; align-items: baseline; padding: 20px 0; border-bottom: 1px solid var(--rule); }
.ledger dt { font-family: var(--display); font-weight: 700; font-size: 17px; color: var(--slate); font-variant-numeric: tabular-nums; }
.ledger dd { font-family: var(--display); font-weight: 700; font-size: clamp(24px, 4.6vw, 36px); letter-spacing: -0.03em; line-height: 1.08; }
.ledger mark { color: inherit; padding: 0 0.16em; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
@media (max-width: 520px) { .ledger div { grid-template-columns: 72px 1fr; gap: 12px; } }

.cover-list { border-top: 3px solid var(--ink); margin-top: 34px; }
.cover-list li { list-style: none; display: grid; grid-template-columns: 220px 1fr auto; gap: 24px; align-items: baseline; padding: 24px 0; border-bottom: 1px solid var(--rule); }
.cover-list b { font-family: var(--display); font-weight: 800; font-size: clamp(28px, 4.4vw, 40px); letter-spacing: -0.035em; line-height: 1; }
.cover-list span { color: var(--slate); }
@media (max-width: 760px) { .cover-list li { grid-template-columns: 1fr; gap: 8px; padding: 22px 0; } }

.rc { display: grid; grid-template-columns: 300px 1fr; gap: 60px; align-items: center; }
.rc { grid-template-columns: 420px 1fr; }
.rc img { width: 100%; height: auto; }
.cobalt { background: #1D3FCB; color: #fff; }
.cobalt .lede { color: #EEF1FF; }
.cobalt .small { color: #C9D3FF; }
.cobalt .rc li { border-color: rgba(255,255,255,0.28); color: #fff; }
.emerald { background: #0E6B4F; color: #fff; }
.emerald .lede { color: #E6F5EE; }
.emerald .small { color: #BFE3D2; }
.circ { display: grid; grid-template-columns: 340px 1fr; gap: 60px; align-items: center; }
.circ ul { list-style: none; margin: 22px 0 26px; }
.circ li { padding: 12px 0; border-bottom: 1px solid rgba(255,255,255,0.28); }
.circ li:first-child { border-top: 1px solid rgba(255,255,255,0.28); }
.circ-sleeve { width: 100%; transform: rotate(-2deg); }
.circ-sleeve .ti { font-size: 40px; }
.circ-sleeve .ar { font-size: 96px; top: 54px; right: 24px; }
.price .per { font-size: 22px; letter-spacing: -0.02em; margin-left: 4px; }
@media (max-width: 820px) { .circ { grid-template-columns: 1fr; gap: 30px; } .circ-sleeve { max-width: 260px; } .circ-sleeve .ti { font-size: 28px; } .circ-sleeve .ar { font-size: 64px; top: 46px; } }
.rc ul { list-style: none; margin: 22px 0 26px; }
.rc li { padding: 12px 0; border-bottom: 1px solid var(--rule); }
.rc li:first-child { border-top: 1px solid var(--rule); }
.buy { display: flex; flex-wrap: wrap; align-items: center; gap: 18px 26px; }
.price { font-family: var(--display); font-weight: 800; font-size: 60px; letter-spacing: -0.05em; line-height: 1; }
@media (max-width: 820px) { .rc { grid-template-columns: 1fr; gap: 30px; } .rc img { max-width: 340px; } .buy .btn { flex: 1 1 100%; } }


/* the Ramadan Money Pack: four product sleeves fanned together under the season word */
.rmd { display: grid; grid-template-columns: 420px 1fr; gap: 60px; align-items: center; }
.fan { position: relative; aspect-ratio: 1 / 1.02; }
.fan .sleeve { position: absolute; width: 50%; }
.fan .sleeve .ti { font-size: clamp(17px, 1.9vw, 23px); }
.fan .sleeve .ar { font-size: clamp(32px, 3.6vw, 48px); top: 32px; right: 12px; }
.fan .s1 { left: 0; top: 0; transform: rotate(-5deg); }
.fan .s2 { left: 52%; top: 3%; transform: rotate(4deg); }
.fan .s3 { left: 26%; top: 51%; transform: rotate(3deg); }
.fan .s4 { left: 53%; top: 52%; transform: rotate(-4deg); }
.season { font-family: 'Amiri Words', serif; color: #FFD84D; font-size: clamp(64px, 9vw, 110px); line-height: 1.1; direction: rtl; display: block; margin-bottom: 6px; }
.rmd ul { list-style: none; margin: 22px 0 26px; }
.rmd li { padding: 12px 0; border-bottom: 1px solid rgba(255,255,255,0.22); }
.rmd li:first-child { border-top: 1px solid rgba(255,255,255,0.22); }
@media (max-width: 820px) { .rmd { grid-template-columns: 1fr; gap: 26px; } .fan { max-width: 360px; } }
.fam { background: #F3B33D; color: #3A1430; }
.fam .lede, .fam .small { color: #4A2418; }
.famg { display: grid; grid-template-columns: 300px 1fr; gap: 64px; align-items: center; }
.famc img { width: 100%; height: auto; display: block; box-shadow: 14px 14px 0 #5E2147; }
.fam .buy { margin-top: 24px; }
@media (max-width: 820px) { .famg { grid-template-columns: 1fr; gap: 36px; } .famc { max-width: 220px; } }
.med h2 { font-size: clamp(40px, 9vw, 92px); line-height: 0.95; letter-spacing: -0.045em; max-width: 10em; }
.med .lede { margin: 24px 0 30px; max-width: 32em; }
.news h2 { max-width: 12em; }
.news .lede { margin-bottom: 26px; }
.news .small { margin-top: 14px; }
"""

sleeves = ""
for i, (no, title, promise, c, t, ar) in enumerate(BRIEFS):
    short = title.replace("The ", "", 1).replace(" Brief", "")
    if i == 0:
        sleeves += '<a class="sleeve" style="--c:%s;--t:%s" href="briefs/riba-exit/" aria-label="%s"><span class="no">Brief %s <span class="play" aria-hidden="true"></span></span><span class="ar" lang="ar" aria-hidden="true">%s</span><span class="ti">%s</span></a>\n      ' % (c, t, title, no, ar, short)
    else:
        sleeves += '<a class="sleeve js-pick" style="--c:%s;--t:%s" href="#waitlist" data-brief="%s" data-promise="%s" aria-label="%s, coming soon. Join the waiting list"><span class="no">Brief %s <span class="soon">Soon</span></span><span class="ar" lang="ar" aria-hidden="true">%s</span><span class="ti">%s</span></a>\n      ' % (c, t, title, promise, title, no, ar, short)


RAMADAN_HOME = """
<section class="navy" id="ramadan">
  <div class="wrap rmd">
    <div class="fan" aria-hidden="true">
      <div class="sleeve s1" style="--c:#C92F3A;--t:#FFFFFF"><span class="no">Brief 01</span><span class="ar" lang="ar">ربا</span><span class="ti">Riba Exit</span></div>
      <div class="sleeve s2" style="--c:#EDE3D1;--t:#0E1630"><span class="no">Planner</span><span class="ar" lang="ar">زاد</span><span class="ti">Ramadan Money Planner</span></div>
      <div class="sleeve s3" style="--c:#1D3FCB;--t:#FFFFFF"><span class="no">Framework</span><span class="ar" lang="ar" style="color:#FFD84D">رزق</span><span class="ti">The Rizq Code</span></div>
    </div>
    <div>
      <span class="season" lang="ar" aria-hidden="true">رمضان</span>
      <h2>The Ramadan Money Pack</h2>
      <p class="lede">Enter Ramadan with your money in order: your zakat worked out, your sadaqah planned, your riba on its way out, and an Eid budget decided before Eid.</p>
      <ul>
        <li>The Rizq Code, with its three tools</li>
        <li>The Riba Exit Brief, audio and action sheet</li>
        <li>The Ramadan Money Planner, to print or fill in</li>
      </ul>
      <div class="buy">
        <div class="price">$39</div>
        <a class="btn btn-act" href="ramadan/">See the pack</a>
      </div>
      <p class="small" style="margin-top:16px">The Rizq Code costs $39 on its own. Until Eid al-Fitr, the Brief and the planner come with it.</p>
    </div>
  </div>
</section>
"""

home = head("", "The Ummah Brief | Know your ummah. Strengthen your home.",
            "The free email that brings the ummah to your table. Every Friday, and every morning of Ramadan: thirty mornings, thirty places, one ummah.",
            "https://ummahbrief.com/", home_css + MORNING_CSS)
home += """
<!--
  EDIT POINTS (all at the bottom of this file)
  GUIDE_URL       where every "free guide" button goes. It points at the guide page on this site.
  BRIEF_ON_SALE   set to true once the Riba Exit Brief can be bought. The waiting list becomes a buy button.
  The forms post to Formspree for now. Replace the form actions when email moves to Systeme.
-->
"""
home += nav("", '<a class="btn btn-act btn-sm" href="#newsletter">Join free</a>')
home += """
<header class="hero home navy" id="top">
  <div class="wrap">
    <h1>Two billion of us. How many do you know?</h1>
    <p class="lede">The Ummah Brief is a free email that brings the ummah to your table: how Muslims live, pray, struggle and help each other, one place at a time. Every Friday, and every morning of Ramadan.</p>
    %(form_top)s
    <p class="small">Five minutes. Always free. Unsubscribe anytime.</p>
  </div>
</header>

%(mornings)s

<section class="shelf-sec" id="briefs">
  <div class="wrap">
    <div class="briefs-top"><h2>When you want to go deeper.</h2><p class="lede">The email is free, and it asks the questions. An audio Brief takes one hard thing at home and gives you the steps.</p></div>
    <div class="shelf">
      %(sleeves)s
    </div>
    <div class="briefs-intro">
      <div>
        <h3 class="big3">One problem. One short audio. One evening of action.</h3>
        <p class="lede">An audio Brief is a guide you can finish on a commute, with a one-page action sheet that tells you exactly what to do next. Some are about money. Most are about the home and the heart. Each one costs $9, and a new one follows most months from April, insha'Allah.</p>
      </div>
      <div class="first-out" id="waitlist">
        <h3 id="wlTitle">First out: The Riba Exit Brief</h3>
        <p id="wlText">You know riba is haram. Nobody showed you the way out. This is a clear order of steps for leaving interest-bearing debt.</p>
        <p class="facts" id="wlFacts">About 18 minutes. Six chapters. Action sheet and transcript. $9.</p>
        <div class="js-brief-wait">
          <form class="row-form" id="briefForm" data-ok="#briefOk" action="https://formspree.io/f/xnjyanyb" method="POST">
            <input type="email" name="email" id="wlEmail" placeholder="Your email address" aria-label="Your email address" autocomplete="email" required>
            <input type="hidden" name="source" id="wlSource" value="Riba Exit Brief waiting list (homepage)">
            <input type="hidden" name="brief" id="wlBrief" value="The Riba Exit Brief">
            <button class="btn btn-act" type="submit">Tell me when it is out</button>
          </form>
          <div class="ok" id="briefOk" role="status">You are on the list. You will hear from us first, insha'Allah.</div>
          <p class="small" id="wlMore" style="margin:14px 0 0">Arriving soon. <a href="briefs/riba-exit/">See what is inside</a></p>
        </div>
        <div class="js-brief-buy" style="display:none">
          <a class="btn btn-act btn-block" href="briefs/riba-exit/">Get the Brief for $9</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>Start with the month, as it actually goes.</h2>
    <dl class="ledger">
      <div><dt>Day 1</dt><dd>The salary arrives.</dd></div>
      <div><dt>Day 21</dt><dd><mark class="hl">It is gone.</mark></dd></div>
      <div><dt>Day 30</dt><dd>You prayed, you gave, you worked hard, and you still feel behind.</dd></div>
    </dl>
    <p class="lede">You are not irresponsible, and you are not lacking in imaan. Nobody ever showed you a halal plan for money.</p>
    <p style="margin-top:28px;display:flex;flex-wrap:wrap;gap:16px 24px;align-items:center;max-width:none"><a class="btn btn-act js-guide" href="guide/">Get the free guide</a><a class="link" href="riba-check/">Or check how much riba you pay</a></p>
  </div>
</section>

<section id="pillars">
  <div class="wrap">
    <h2>One ummah starts in one home.</h2>
    <p class="lede">Knowing each other is the first step. Looking after what is in our own hands is the second.</p>
    <ul class="cover-list">
      <li><b>Wealth</b><span>Halal provision, and a way out of riba.</span><a class="link" href="guide/">The free guide</a></li>
      <li><b>Home</b><span>Marriage, children, parents and the ties that need mending.</span><a class="link" href="#briefs">The audio Briefs</a></li>
      <li><b>Heart</b><span>Anger, worry, grief and the tongue: the struggles nobody sees.</span><a class="link" href="#briefs">The audio Briefs</a></li>
      <li><b>The ummah</b><span>News and life from Muslims around the world, often from the people living it.</span><a class="link" href="ground/">Send us news</a></li>
      <li><b>Unity</b><span>Free mediation for families, businesses and communities in dispute.</span><a class="link" href="mediation/">Request mediation</a></li>
    </ul>
  </div>
</section>

""" + (RAMADAN_HOME if RAMADAN_SEASON else "") + """
<section class="navy med" id="revival">
  <div class="wrap">
    <h2>The Ummah cannot rise divided.</h2>
    <p class="lede">If a dispute is dividing your family, your business or your community, we offer Islamic mediation to help resolve it. It is free, and it always will be.</p>
    <a class="btn btn-line" href="mediation/">Request free mediation</a>
  </div>
</section>

<section class="news" id="newsletter">
  <div class="wrap">
    <h2>Come and sit with your ummah.</h2>
    <p class="lede">One email. Real places, real people, one thing you can do. Checked, calm and always free.</p>
    %(form_end)s
    <p class="small">Unsubscribe anytime. Here is our <a href="privacy/">privacy notice</a>.</p>
  </div>
</section>
""" % {"sleeves": sleeves, "form_end": news_form("", "home-end")}
home += footer("")
home += """<div class="sticky" id="sticky"><a class="btn btn-act btn-block" href="#newsletter">Join free</a></div>
<script>
var GUIDE_URL = 'guide/';
var BRIEF_ON_SALE = false;

document.querySelectorAll('.js-guide').forEach(function (a) { a.href = GUIDE_URL; });
if (BRIEF_ON_SALE) {
  document.querySelectorAll('.js-brief-wait').forEach(function (el) { el.style.display = 'none'; });
  document.querySelectorAll('.js-brief-buy').forEach(function (el) { el.style.display = 'block'; });
}

// Tapping a Brief that is not out yet turns the card into that Brief's waiting list.
document.querySelectorAll('.js-pick').forEach(function (a) {
  a.addEventListener('click', function (e) {
    e.preventDefault();
    var name = a.dataset.brief, card = document.getElementById('waitlist');
    document.getElementById('wlTitle').textContent = 'Coming soon: ' + name;
    document.getElementById('wlText').textContent = a.dataset.promise + ' Leave your email and we will tell you the day it is out.';
    document.getElementById('wlFacts').style.display = 'none';
    document.getElementById('wlMore').style.display = 'none';
    document.getElementById('wlSource').value = name + ' waiting list (homepage)';
    document.getElementById('wlBrief').value = name;
    card.style.setProperty('--pick', a.style.getPropertyValue('--c'));
    document.querySelectorAll('.js-brief-buy').forEach(function (el) { el.style.display = 'none'; });
    document.querySelectorAll('.js-brief-wait').forEach(function (el) { el.style.display = 'block'; });
    var form = document.getElementById('briefForm'), ok = document.getElementById('briefOk');
    form.style.display = ''; ok.style.display = 'none';
    var btn = form.querySelector('button'); btn.disabled = false; btn.textContent = 'Tell me when it is out';
    card.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' });
    setTimeout(function () { document.getElementById('wlEmail').focus({ preventScroll: true }); }, 500);
  });
});
%s%s
</script>
</body>
</html>
""" % (sticky_js("#newsletter"), FORM_JS)
home = home.replace("%(sleeves)s", sleeves).replace("%(form_top)s", news_form("", "home-top")).replace("%(mornings)s", MORNINGS_HOME)  # the season block splits the template, so fill the shelf here
assert "%(" not in home and "%%" not in home
write("index.html", home)

# ───────────────────────── MEDIATION ─────────────────────────
med_css = """
.hero { padding: 54px 0 70px; }
.hero h1 { font-size: clamp(44px, 10.5vw, 104px); line-height: 0.94; letter-spacing: -0.045em; max-width: 10em; }
.hero .lede { margin: 26px 0 30px; max-width: 32em; }
.principles { border-top: 3px solid var(--ink); margin-top: 34px; }
.principles li { list-style: none; display: grid; grid-template-columns: 240px 1fr; gap: 24px; align-items: baseline; padding: 24px 0; border-bottom: 1px solid var(--rule); }
.principles b { font-family: var(--display); font-weight: 800; font-size: clamp(26px, 4.2vw, 36px); letter-spacing: -0.035em; line-height: 1; }
.principles span { color: var(--slate); }
.steps { list-style: none; counter-reset: s; margin-top: 30px; max-width: 760px; }
.steps li { counter-increment: s; display: grid; grid-template-columns: 62px 1fr; gap: 14px; align-items: baseline; padding: 20px 0; border-bottom: 1px solid var(--rule); }
.steps li::before { content: counter(s); font-family: var(--display); font-weight: 800; font-size: 44px; letter-spacing: -0.04em; line-height: 0.9; }
.steps b { font-family: var(--display); font-weight: 700; font-size: 22px; letter-spacing: -0.02em; display: block; margin-bottom: 2px; }
.steps span { color: var(--slate); }
.form-card { background: var(--white); border: 2px solid var(--ink); border-radius: 18px; padding: 30px; max-width: 760px; margin-top: 30px; }
.field { margin-bottom: 18px; }
.field label { display: block; font-family: var(--display); font-weight: 700; font-size: 16px; margin-bottom: 7px; }
.field input, .field textarea, .field select { width: 100%; min-width: 0; max-width: 100%; font-family: var(--display); font-size: 17px; color: var(--ink); background: var(--chalk); border: 2px solid var(--ink); border-radius: 12px; padding: 13px 15px; }
.field textarea { min-height: 140px; resize: vertical; }
.field input:focus, .field textarea:focus, .field select:focus { outline: 3px solid var(--action); outline-offset: 2px; }
.two { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 16px; }
.form-card form { min-width: 0; }
.note { border-left: 4px solid var(--ink); padding: 4px 0 4px 18px; margin-top: 30px; color: var(--slate); font-size: 17.5px; max-width: 760px; }
@media (max-width: 760px) { .principles li { grid-template-columns: 1fr; gap: 8px; } .two { grid-template-columns: 1fr; gap: 0; } .form-card { padding: 22px 18px; } }
"""
med = head("../", "Free Islamic mediation | The Ummah Brief",
           "If a dispute is dividing your family, your business or your community, The Ummah Brief offers free, confidential Islamic mediation.",
           "https://ummahbrief.com/mediation/", med_css)
med += "\n<!-- Check the three steps under 'How it works' against how you actually run mediation, and correct them if needed. -->\n"
med += nav("../", '<a class="btn btn-act btn-sm" href="#request">Request</a>')
med += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>The Ummah cannot rise divided.</h1>
    <p class="lede">If a dispute is dividing your family, your business or your community, we offer Islamic mediation to help resolve it. It is free, and it always will be.</p>
    <a class="btn btn-act" href="#request">Request mediation</a>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>What you can expect from us.</h2>
    <ul class="principles">
      <li><b>Unbiased</b><span>We take no side. We help both parties reach a resolution they both accept.</span></li>
      <li><b>Islamic</b><span>Guided by the principles of sulh, reconciliation, in Quran and Sunnah.</span></li>
      <li><b>Confidential</b><span>What you share is read only to respond to you. It is never published and never used for marketing.</span></li>
      <li><b>Free</b><span>There is no charge, now or later. This service is why The Ummah Brief exists.</span></li>
    </ul>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>How it works.</h2>
    <ol class="steps">
      <li><div><b>You tell us what is happening</b><span>Use the form below. A short description is enough at this stage.</span></div></li>
      <li><div><b>We reply within 5 working days</b><span>By email, to the address you give us.</span></div></li>
      <li><div><b>If everyone is willing, we begin</b><span>Mediation only works when all parties agree to take part.</span></div></li>
    </ol>
  </div>
</section>

<section id="request">
  <div class="wrap">
    <h2>Request mediation.</h2>
    <p class="lede">Everything on this form is confidential.</p>
    <div class="form-card">
      <form id="mediationForm" data-ok="#medOk" action="https://formspree.io/f/xkoezjkb" method="POST">
        <div class="two">
          <div class="field"><label for="m-name">Your name</label><input id="m-name" type="text" name="name" autocomplete="name" required></div>
          <div class="field"><label for="m-email">Email address</label><input id="m-email" type="email" name="email" autocomplete="email" required></div>
        </div>
        <div class="field"><label for="m-type">What kind of dispute is it?</label><input id="m-type" type="text" name="dispute_type" placeholder="Family, business, community" required></div>
        <div class="field"><label for="m-desc">Describe it briefly</label><textarea id="m-desc" name="description" placeholder="You do not need to share every detail yet." required></textarea></div>
        <div class="field"><label for="m-will">Are all parties willing to take part?</label>
          <select id="m-will" name="parties_willing"><option>Yes</option><option>No</option><option selected>Unsure</option></select></div>
        <button type="submit" class="btn btn-act btn-block">Send my request</button>
        <p class="small" style="margin-top:14px">We reply within 5 working days. See our <a href="../privacy/">privacy notice</a> for how your information is handled.</p>
      </form>
      <div class="ok" id="medOk" role="status">Your request has been received. We will reply within 5 working days, insha'Allah. JazakAllahu khayran.</div>
    </div>
    <p class="note">Mediation is voluntary. It is not legal advice and it does not replace a court, a lawyer or the authorities. If anyone is at risk of harm, contact your local emergency services first.</p>
  </div>
</section>
"""
med += footer("../")
med += """<div class="sticky" id="sticky"><a class="btn btn-act btn-block" href="#request">Request mediation</a></div>
<script>%s%s</script>
</body>
</html>
""" % (sticky_js("#request"), FORM_JS)
write("mediation/index.html", med)

# ───────────────────────── RIBA EXIT BRIEF ─────────────────────────
no, title, promise, c, t, ar = BRIEFS[0]
brief_css = """
.hero { padding: 46px 0 64px; }
.hero-grid { display: grid; grid-template-columns: 1fr 290px; gap: 56px; align-items: center; }
.hero h1 { font-size: clamp(42px, 9.6vw, 88px); line-height: 0.94; letter-spacing: -0.045em; }
.hero .lede { margin: 24px 0 14px; max-width: 30em; }
.hero .facts { font-family: var(--display); font-weight: 600; font-size: 16px; color: var(--white); margin-bottom: 26px; }
.hero .sleeve { transform: rotate(3deg); }
.hero .sleeve .ti { font-size: 42px; }
.hero .sleeve .ar { font-size: 88px; right: 26px; top: 54px; }
.hero .small { margin-top: 14px; }
@media (max-width: 860px) { .hero-grid { grid-template-columns: 1fr; gap: 26px; } .hero-grid .sleeve { order: -1; width: 150px; padding: 12px; } .hero .sleeve .ti { font-size: 23px; } .hero .sleeve .ar { font-size: 44px; right: 12px; top: 34px; } .hero .btn { display: block; width: 100%%; } }
.pull { font-family: var(--display); font-weight: 800; font-size: clamp(28px, 5.4vw, 46px); letter-spacing: -0.035em; line-height: 1.04; max-width: 18em; margin: 30px 0; }
.pull mark { color: inherit; padding: 0 0.14em; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.rows { border-top: 3px solid var(--ink); margin-top: 30px; max-width: 820px; }
.rows li { list-style: none; padding: 20px 0; border-bottom: 1px solid var(--rule); }
.rows b { font-family: var(--display); font-weight: 700; font-size: 23px; letter-spacing: -0.02em; display: block; }
.rows span { color: var(--slate); }
.chapters { list-style: none; counter-reset: c; border-top: 3px solid var(--ink); margin-top: 30px; max-width: 820px; }
.chapters li { counter-increment: c; display: grid; grid-template-columns: 62px 1fr; gap: 14px; align-items: baseline; padding: 18px 0; border-bottom: 1px solid var(--rule); }
.chapters li::before { content: counter(c); font-family: var(--display); font-weight: 800; font-size: 44px; letter-spacing: -0.04em; line-height: 0.9; color: %(c)s; }
.chapters b { font-family: var(--display); font-weight: 700; font-size: 23px; letter-spacing: -0.02em; display: block; }
.chapters span { color: var(--slate); }
.fit { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 30px; max-width: 900px; }
.fit div { border: 2px solid var(--ink); border-radius: 16px; padding: 24px; background: var(--white); }
.fit h3 { margin-bottom: 8px; }
.fit p { color: var(--slate); font-size: 18px; }
@media (max-width: 700px) { .fit { grid-template-columns: 1fr; } }
.get h2 { font-size: clamp(40px, 9vw, 84px); line-height: 0.95; letter-spacing: -0.045em; max-width: 11em; }
.get .price { font-family: var(--display); font-weight: 800; font-size: clamp(90px, 20vw, 170px); letter-spacing: -0.06em; line-height: 0.9; margin: 26px 0 8px; }
.get .lede { margin-bottom: 26px; }
.get .small { margin-top: 14px; }
.guar { border-left: 4px solid var(--white); padding: 4px 0 4px 18px; margin-top: 26px; max-width: 34em; }
.faq dt { font-family: var(--display); font-weight: 700; font-size: 23px; letter-spacing: -0.02em; line-height: 1.2; margin-top: 28px; }
.faq dd { color: var(--slate); margin-top: 6px; max-width: 36em; }
""" % {"c": c}
brief = head("../../", "The Riba Exit Brief | The Ummah Brief",
             "You know riba is haram. Nobody showed you the way out. A short audio Brief with a clear order of steps for leaving interest-bearing debt. $9.",
             "https://ummahbrief.com/briefs/riba-exit/", brief_css)
brief += """
<!--
  HOW TO PUT THIS BRIEF ON SALE
  Set CHECKOUT_URL (at the bottom of this file) to the Systeme checkout link.
  While it is empty, the page collects a waiting list.
  Before launch, confirm the audio length and the refund period, and name the scholar who reviewed it.
-->
"""
brief += nav("../../", '<a class="btn btn-act btn-sm js-nav-cta" href="#get">Join the list</a>')
brief += """
<header class="hero navy" id="top">
  <div class="wrap hero-grid">
    <div>
      <h1>You know riba is haram. Nobody showed you the way out.</h1>
      <p class="lede">A short audio Brief with a clear order of steps for leaving interest-bearing debt. Listen once. Start tonight.</p>
      <p class="facts">About 18 minutes. Six chapters. Action sheet and transcript. $9.</p>
      <div class="js-wait">
        <form class="row-form" data-ok="#ok1" action="https://formspree.io/f/xnjyanyb" method="POST">
          <input type="email" name="email" placeholder="Your email address" aria-label="Your email address" autocomplete="email" required>
          <input type="hidden" name="source" value="Riba Exit Brief waiting list (brief page)">
          <button class="btn btn-act" type="submit">Tell me when it is out</button>
        </form>
        <div class="ok" id="ok1" role="status">You are on the list. You will hear from us first, insha'Allah.</div>
        <p class="small">Arriving soon. One email when it is ready.</p>
      </div>
      <div class="js-buy" style="display:none">
        <a class="btn btn-act js-checkout" href="#">Get the Brief for $9</a>
        <p class="small">One payment. Instant access. Pay securely with PayPal.</p>
      </div>
    </div>
    <div class="sleeve" style="--c:%(c)s;--t:%(t)s" aria-hidden="true"><span class="no">Brief 01 <span class="play"></span></span><span class="ar" lang="ar">ربا</span><span class="ti">Riba Exit Brief</span></div>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>You know your minimum payments. Do you know what the debt costs you?</h2>
    <p class="lede">Most Muslims in debt can tell you what they pay each month. Very few can tell you how much of it is riba.</p>
    <p class="pull">This Brief starts by <mark class="hl">finding that number.</mark> Then it gives you the order for bringing it to zero.</p>
    <p class="lede">No lecture, and no guilt. Millions of Muslims were handed a credit card at eighteen and a loan at twenty-two, and nobody explained the cost.</p>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>What you get.</h2>
    <ul class="rows">
      <li><b>The audio</b><span>Six short chapters you can finish on a commute.</span></li>
      <li><b>The one-page action sheet</b><span>Your Riba Map, your exit order and a monthly tracker.</span></li>
      <li><b>The full transcript</b><span>For when you would rather read than listen.</span></li>
      <li><b>One gift copy</b><span>Send the Brief to someone you care about, free.</span></li>
    </ul>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>Six chapters, about three minutes each.</h2>
    <ol class="chapters">
      <li><div><b>Why you are here</b><span>What the Qur'an says about riba, and the door it leaves open.</span></div></li>
      <li><div><b>The freeze</b><span>Stop new riba entering your life before you pay off a cent.</span></div></li>
      <li><div><b>The Riba Map</b><span>Find the exact amount of interest leaving your account each month.</span></div></li>
      <li><div><b>The order of exit</b><span>Which debt to attack first, and why the order matters.</span></div></li>
      <li><div><b>Finding the money</b><span>Three places it comes from, and two calls most people never make.</span></div></li>
      <li><div><b>Staying out</b><span>The habits that replace the credit card for good.</span></div></li>
    </ol>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>Is this Brief for you?</h2>
    <div class="fit">
      <div><h3>Yes, if</h3><p>You carry a credit card balance, a personal loan, car finance or an overdraft, and you want out.</p></div>
      <div><h3>No, if</h3><p>You want a ruling on your mortgage, or personal financial advice. This is education, and it says so plainly.</p></div>
    </div>
  </div>
</section>

<section class="navy get" id="get">
  <div class="wrap">
    <h2>One evening. One clear order of steps.</h2>
    <div class="price">$9</div>
    <p class="lede">One payment. No subscription.</p>
    <div class="js-wait">
      <form class="row-form" data-ok="#ok2" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="email" name="email" placeholder="Your email address" aria-label="Your email address" autocomplete="email" required>
        <input type="hidden" name="source" value="Riba Exit Brief waiting list (brief page, bottom)">
        <button class="btn btn-act" type="submit">Tell me when it is out</button>
      </form>
      <div class="ok" id="ok2" role="status">You are on the list. You will hear from us first, insha'Allah.</div>
      <p class="small">Arriving soon. One email when it is ready.</p>
    </div>
    <div class="js-buy" style="display:none">
      <a class="btn btn-act js-checkout" href="#">Get the Brief for $9</a>
      <p class="guar">Listen to it. If it does not help, reply to your delivery email within 14 days and you will be refunded in full.</p>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>Before you decide.</h2>
    <dl class="faq">
      <dt>Will this tell me what to do about my home loan?</dt>
      <dd>No. Scholars differ on home finance, and your country and circumstances matter. The Brief tells you which three actions to take, and deals fully with every other kind of interest-bearing debt.</dd>
      <dt>I am not good with numbers. Will I manage?</dt>
      <dd>Yes. The action sheet asks for four things per debt and one simple sum. If you can read a bank statement, you can do this.</dd>
      <dt>How do I listen?</dt>
      <dd>You get a link by email. Play it in your browser or download the audio to your phone.</dd>
      <dt>Is this financial advice?</dt>
      <dd>No. It is general education. It is not personal financial advice and it is not a fatwa.</dd>
    </dl>
  </div>
</section>
""" % {"c": c, "t": t}
brief += footer("../../")
brief += """<div class="sticky" id="sticky"><a class="btn btn-act btn-block js-sticky" href="#get">Join the waiting list</a></div>
<script>
var CHECKOUT_URL = '';

if (CHECKOUT_URL) {
  document.querySelectorAll('.js-wait').forEach(function (el) { el.style.display = 'none'; });
  document.querySelectorAll('.js-buy').forEach(function (el) { el.style.display = 'block'; });
  document.querySelectorAll('.js-checkout').forEach(function (a) { a.href = CHECKOUT_URL; });
  var n = document.querySelector('.js-nav-cta'); n.textContent = 'Get it for $9'; n.href = CHECKOUT_URL;
  var s = document.querySelector('.js-sticky'); s.textContent = 'Get the Brief for $9'; s.href = CHECKOUT_URL;
}
%s%s
</script>
</body>
</html>
""" % (sticky_js("#get"), FORM_JS)
write("briefs/riba-exit/index.html", brief)

# ───────────────────────── PRIVACY AND TERMS ─────────────────────────
doc_css = """
main { padding: 54px 0 80px; }
main .wrap { max-width: 760px; }
main h1 { font-size: clamp(40px, 9vw, 72px); letter-spacing: -0.045em; line-height: 0.96; margin-bottom: 10px; }
main h2 { font-size: 26px; letter-spacing: -0.025em; line-height: 1.15; margin: 38px 0 8px; }
main p, main li { margin-bottom: 12px; }
main ul { padding-left: 22px; }
main .small { margin-bottom: 30px; }
footer { padding-bottom: 46px; }
"""
privacy = """
<p>The Ummah Brief respects your privacy. This notice explains what we collect, why, and the choices you have.</p>
<h2>Who we are</h2>
<p>The Ummah Brief publishes educational content and digital products at ummahbrief.com. You can reach us at <a href="mailto:salaam@ummahbrief.com">salaam@ummahbrief.com</a>.</p>
<h2>What we collect</h2>
<ul>
<li><strong>Newsletter, free guide and waiting lists:</strong> your email address, and your first name if you give it.</li>
<li><strong>Purchases:</strong> your name, email address and order details. Payment is handled by PayPal. We never see or store your card details.</li>
<li><strong>Mediation requests:</strong> your name, email address and what you choose to tell us about the dispute.</li>
<li><strong>The Riba Check:</strong> the debt figures you type are worked out inside your own browser. They are never sent to us or stored. Only your email address is sent, if you choose to enter it.</li>
<li><strong>A note on your device:</strong> when you sign up, your browser remembers one setting saying so, so the Riba Check does not ask for your email again. It holds no name, email or figures, and you can clear it by clearing your browser's site data.</li>
<li><strong>The Ledger:</strong> the story you submit and your email address. Stories are only ever published with identifying details removed.</li>
<li><strong>News you send us:</strong> your report, your email address and country, and the name you choose. We publish only the report, that name and the country, and only after you have seen the final words. We delete reports we do not use within six months.</li>
<li><strong>Your morning (the 30 mornings):</strong> what you tell us, your email address, your city and country, and the name you choose. We publish only the words you approve, that name and the place. We delete what we do not use within six months.</li>
<li><strong>Messages:</strong> whatever you send us by email or WhatsApp.</li>
</ul>
<h2>How we use it</h2>
<ul>
<li>To send what you asked for: the guide, the newsletter, your purchase.</li>
<li>To reply to your mediation request or message.</li>
<li>To tell you about our own products. Every email has an unsubscribe link.</li>
</ul>
<p>We do not sell your information, and we do not share it with other organisations for their marketing.</p>
<h2>Mediation requests</h2>
<p>What you share in a mediation request is treated as confidential. It is read only for the purpose of responding to you, it is never used for marketing, and it is never published.</p>
<h2>Services we use</h2>
<p>We use trusted providers to run the site and deliver email, and they process your information on our behalf: Formspree (forms), Beehiiv and Systeme.io (email and checkout), PayPal (payments), GitHub Pages and Netlify (hosting), and AI tools that help us draft and translate. Some of them store data outside your country.</p>
<h2>How long we keep it</h2>
<p>We keep your email address until you unsubscribe or ask us to delete it. We keep purchase records for as long as tax law requires. We delete mediation requests once the matter is closed, unless you ask us to keep them.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct or delete the information we hold about you, and you can unsubscribe at any time. Email <a href="mailto:salaam@ummahbrief.com">salaam@ummahbrief.com</a> and we will respond within 30 days. Depending on where you live, you also have the right to complain to your data protection regulator.</p>
<h2>Changes</h2>
<p>If this notice changes, the new version will be posted here with a new date.</p>
"""
terms = """
<p>These terms apply when you use ummahbrief.com or buy from The Ummah Brief.</p>
<h2>What we sell</h2>
<p>We sell digital educational products: the audio Briefs and The Rizq Code. Prices are shown in US dollars and are charged once unless a product clearly says it is a subscription.</p>
<h2>Delivery</h2>
<p>Digital products are delivered by email straight after payment. If yours has not arrived within an hour, check your spam folder, then email <a href="mailto:salaam@ummahbrief.com">salaam@ummahbrief.com</a>.</p>
<h2>Refunds</h2>
<p>The Rizq Code has a 30-day money-back guarantee. Email <a href="mailto:salaam@ummahbrief.com">salaam@ummahbrief.com</a> within 30 days of purchase and we will refund you in full to your original payment method. You do not need to give a reason.</p>
<p>Audio Briefs can be refunded within 14 days of purchase in the same way.</p>
<h2>The Ramadan Money Pack</h2>
<p>The Ramadan Money Pack is a one-off purchase, sold before and during Ramadan. It includes The Rizq Code, so it carries The Rizq Code's 30-day money-back guarantee.</p>
<h2>Partners (affiliates)</h2>
<p>Partners are individual online creators who recommend our products for a commission. Every partner must say clearly that they earn from the link, make no promise of income or results, and give no religious rulings. Commissions are paid after the refund period ends. We may end a partnership that breaks these rules.</p>
<h2>Education, not advice</h2>
<p>Everything we publish is general education. It is not personal financial, investment, tax or legal advice, and it is not a fatwa. We do not know your circumstances. Before making a financial decision, speak to a qualified adviser, and take religious questions to a scholar you trust. Our Briefs on anger, worry, grief and family are not therapy or medical care. If you are struggling to cope, or you or anyone at home is unsafe, contact a doctor, a counsellor or your local emergency services. We make no promise about the income or results you will achieve.</p>
<h2>Your licence</h2>
<p>When you buy a product, it is for your own personal use. Please do not resell it, publish it or share your download with others. If someone you know would benefit, send them to the site.</p>
<h2>Mediation</h2>
<p>Our mediation service is free and voluntary. It is not legal advice and does not replace a court, a lawyer or the authorities. If anyone is at risk of harm, contact your local emergency services.</p>
<h2>Liability</h2>
<p>To the extent the law allows, our liability to you for any product is limited to the amount you paid for it. Nothing in these terms removes rights you have under consumer law where you live.</p>
<h2>Contact</h2>
<p>Questions about these terms: <a href="mailto:salaam@ummahbrief.com">salaam@ummahbrief.com</a>.</p>
"""
for slug, ttl, body in [("privacy", "Privacy notice", privacy), ("terms", "Terms and refunds", terms)]:
    page = head("../", ttl + " | The Ummah Brief", ttl + " for The Ummah Brief.", "https://ummahbrief.com/%s/" % slug, doc_css)
    page += "\n<!-- DRAFT written November 2026. Read it, correct anything that is not true of how you operate, and have it checked before relying on it. -->\n"
    page += nav("../", "")
    page += '<main><div class="wrap"><h1>%s</h1><p class="small">Last updated 29 December 2026</p>%s</div></main>\n' % (ttl, body)
    page += footer("../")
    page += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
    write("%s/index.html" % slug, page)


# ───────────────────────── FREE GUIDE ─────────────────────────
LEAK_ROWS = [("#C92F3A", "Interest you never see", "The riba inside your monthly payments."),
             ("#F2B632", "Money that leaves while you sleep", "Subscriptions, fees and forgotten debits."),
             ("#17837C", "A lifestyle that grew with the salary", "Every raise spent before it arrives."),
             ("#5B2A6E", "Giving without a plan", "Generosity in amounts you never chose."),
             ("#2F7FD1", "Money with no job", "What is left over has no destination.")]
guide_css = """
.hero { padding: 48px 0 66px; }
.hero-grid { display: grid; grid-template-columns: 1fr 300px; gap: 60px; align-items: center; }
.hero h1 { font-size: clamp(54px, 13vw, 124px); line-height: 0.88; letter-spacing: -0.05em; }
.hero .lede { margin: 24px 0 26px; max-width: 28em; }
.hero .small { margin-top: 14px; max-width: 34em; }
.pdf { transform: rotate(3deg); border-radius: 6px; box-shadow: 0 30px 70px rgba(4,9,26,0.6), 0 0 0 1.5px rgba(255,255,255,0.35); width: 100%; height: auto; }
@media (max-width: 860px) { .hero-grid { grid-template-columns: 1fr; gap: 34px; } .pdf { max-width: 210px; margin-left: 6px; } }
.leaks { list-style: none; counter-reset: l; border-top: 3px solid var(--ink); margin-top: 30px; max-width: 860px; }
.leaks li { counter-increment: l; display: grid; grid-template-columns: 62px 1fr; gap: 14px; align-items: baseline; padding: 18px 0; border-bottom: 1px solid var(--rule); }
.leaks li::before { content: counter(l); font-family: var(--display); font-weight: 800; font-size: 44px; letter-spacing: -0.04em; line-height: 0.9; color: var(--c); }
.leaks b { font-family: var(--display); font-weight: 700; font-size: 24px; letter-spacing: -0.025em; display: block; line-height: 1.15; }
.leaks span { color: var(--slate); }
.need { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 30px; max-width: 860px; }
.need div { border: 2px solid var(--ink); border-radius: 16px; padding: 22px; background: var(--chalk); }
.need b { font-family: var(--display); font-weight: 800; font-size: 30px; letter-spacing: -0.035em; display: block; line-height: 1; margin-bottom: 6px; }
.need span { color: var(--slate); font-size: 17.5px; }
@media (max-width: 700px) { .need { grid-template-columns: 1fr; } }
.again h2 { font-size: clamp(40px, 9vw, 84px); line-height: 0.95; letter-spacing: -0.045em; max-width: 11em; }
.again .lede { margin: 22px 0 26px; }
footer { padding-bottom: 46px; }
"""
form_html = """<form class="row-form" data-ok="#%(ok)s" data-next="thanks/" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="email" name="email" placeholder="Your email address" aria-label="Your email address" autocomplete="email" required>
        <input type="hidden" name="source" value="Free guide: Where did it go? (%(where)s)">
        <button class="btn btn-act" type="submit">Send me the guide</button>
        <label class="tick"><input type="checkbox" name="notify" value="%(tick)s"><span>Tell me when %(tick)s is out.</span></label>
      </form>
      <div class="ok" id="%(ok)s" role="status">Done. <a href="thanks/">Open your guide</a></div>"""
g = head("../", "Where did it go? A free guide | The Ummah Brief",
         "The five places a halal income disappears, and how to find yours in 15 minutes. A free guide from The Ummah Brief.",
         "https://ummahbrief.com/guide/", guide_css)
g += "\n<!-- The guide signups arrive in Formspree labelled 'Free guide: Where did it go?'. After signing up, people go to thanks/ where the PDF is. -->\n"
g += nav("../", "")
g += """
<header class="hero navy" id="top">
  <div class="wrap hero-grid">
    <div>
      <h1>Where did it go?</h1>
      <p class="lede">You earn halal, and by the end of the month nothing is left. This free guide shows the five places it disappears, and how to find yours in 15 minutes.</p>
      %(form1)s
      <p class="small">Free. You will also get The Ummah Brief, our free email, every Friday and every morning of Ramadan, and you can unsubscribe anytime. See our <a href="../privacy/">privacy notice</a>.</p>
    </div>
    <img class="pdf" src="cover.png" alt="Cover of the guide: Where did it go?" width="437" height="620">
  </div>
</header>

<section>
  <div class="wrap">
    <h2>The five leaks.</h2>
    <p class="lede">Most households that feel stuck do not have an income problem. They have leaks they have never measured.</p>
    <ol class="leaks">
      %(rows)s
    </ol>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>For each leak, you get three things.</h2>
    <div class="need">
      <div><b>Three signs</b><span>Tick the ones you recognise, so you know if the leak is yours.</span></div>
      <div><b>A number</b><span>A three-minute way to work out what it costs you each month.</span></div>
      <div><b>One fix</b><span>A first step you can take the same day.</span></div>
    </div>
    <p class="lede" style="margin-top:30px">All you need is last month's bank statement, a pen and 15 minutes.</p>
  </div>
</section>

<section class="navy again">
  <div class="wrap">
    <h2>Find out where yours goes.</h2>
    <p class="lede">Nine short pages. No budget, no app, no spreadsheet.</p>
    %(form2)s
  </div>
</section>
""" % {"form1": form_html % {"ok": "gOk1", "where": "top", "tick": TICK_OFFER}, "form2": form_html % {"ok": "gOk2", "where": "bottom", "tick": TICK_OFFER},
       "rows": "\n      ".join('<li style="--c:%s"><div><b>%s</b><span>%s</span></div></li>' % r for r in LEAK_ROWS)}
g += footer("../")
g += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
write("guide/index.html", g)

thanks_css = """
.hero { padding: 56px 0 70px; }
.hero h1 { font-size: clamp(46px, 11vw, 104px); line-height: 0.92; letter-spacing: -0.045em; max-width: 9em; }
.hero .lede { margin: 24px 0 30px; max-width: 30em; }
.hero .btn-act { font-size: 19px; padding: 18px 32px; }
.hero .small { margin-top: 16px; }
.nexts { border-top: 3px solid var(--ink); margin-top: 30px; max-width: 860px; }
.nexts a { display: grid; grid-template-columns: 1fr auto; gap: 20px; align-items: center; padding: 24px 0; border-bottom: 1px solid var(--rule); text-decoration: none; }
.nexts b { font-family: var(--display); font-weight: 800; font-size: clamp(24px, 4vw, 32px); letter-spacing: -0.035em; line-height: 1.05; display: block; }
.nexts span { color: var(--slate); }
.nexts i { font-family: var(--display); font-style: normal; font-weight: 700; font-size: 16px; text-decoration: underline; text-underline-offset: 4px; white-space: nowrap; }
@media (max-width: 600px) { .nexts a { grid-template-columns: 1fr; gap: 8px; } }
.free { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin-top: 30px; max-width: 860px; }
.free a, .free div { display: block; border: 2px solid var(--ink); border-radius: 16px; padding: 24px; background: var(--chalk); text-decoration: none; }
.free b { font-family: var(--display); font-weight: 800; font-size: 26px; letter-spacing: -0.03em; line-height: 1.05; display: block; margin-bottom: 8px; }
.free span { color: var(--slate); display: block; margin-bottom: 14px; }
.free i { font-family: var(--display); font-style: normal; font-weight: 700; font-size: 16px; text-decoration: underline; text-underline-offset: 4px; }
.free .wide { grid-column: 1 / -1; }
.free audio { width: 100%; margin-top: 4px; }
@media (max-width: 700px) { .free { grid-template-columns: 1fr; } }
footer { padding-bottom: 46px; }
"""
t = head("../../", "Your guide is ready | The Ummah Brief", "Download Where did it go?, the free guide from The Ummah Brief.",
         "https://ummahbrief.com/guide/thanks/", thanks_css).replace('<meta name="color-scheme" content="light">', '<meta name="color-scheme" content="light">\n<meta name="robots" content="noindex">')
t += nav("../../", "")
t += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>Your guide is ready.</h1>
    <p class="lede">JazakAllahu khayran. Open it now, with last month's bank statement and a pen beside you. It takes 15 minutes.</p>
    <a class="btn btn-act" href="../where-did-it-go.pdf">Open the guide</a>
    <p class="small">It opens as a PDF. Save it to your phone so you can come back to your leak sheet.</p>
  </div>
</header>

<section class="white">
  <div class="wrap">
    <h2>Two more, free. No more forms.</h2>
    <div class="free">
      %(sample)s<a href="../../riba-check/"><b>The Riba Check</b><span>Put a number on leak one. Enter your debts and see the riba leaving your account each month, and the order to clear them in. Your figures stay on your phone.</span><i>Open the Riba Check</i></a>
      <a href="../../ledger/"><b>The Ledger</b><span>Real money stories from Muslim households, published without names. Send yours, and we may answer it with the three steps we would take.</span><i>Read or send a story</i></a>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>When you have found your leaks.</h2>
    <div class="nexts">
      <a href="../../briefs/riba-exit/"><div><b>If riba was your biggest number</b><span>The Riba Exit Brief is a short audio with a clear order of steps for leaving interest-bearing debt.</span></div><i>Join the list</i></a>
      <a href="../../rizq-code/"><div><b>If you want the whole plan</b><span>The Rizq Code is the complete halal wealth framework, with a 30-day action plan.</span></div><i>See what is inside</i></a>
      <a href="../../mediation/"><div><b>If money is dividing your family</b><span>We offer Islamic mediation. It is free, and it always will be.</span></div><i>Request mediation</i></a>
    </div>
  </div>
</section>
"""
t = t.replace("%(sample)s", ('<div class="wide"><b>Hear the first five minutes of the Riba Exit Brief</b><span>The opening of our first audio Brief, free. Press play while you look at your statement.</span><audio controls preload="none" src="%s"></audio></div>\n      ' % SAMPLE_URL) if SAMPLE_URL else "")
t += footer("../../")
t += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
write("guide/thanks/index.html", t)


# ───────────────────────── RIBA CHECK ─────────────────────────
rc_css = """
.hero { padding: 48px 0 58px; }
.hero h1 { font-size: clamp(46px, 11vw, 104px); line-height: 0.9; letter-spacing: -0.05em; max-width: 9.5em; }
.hero .lede { margin: 22px 0 0; max-width: 30em; }
.tool { padding: 44px 0 76px; }
.card { background: var(--white); border: 2px solid var(--ink); border-radius: 18px; padding: 26px; max-width: 860px; }
.cur { display: flex; align-items: center; gap: 12px; margin-bottom: 18px; font-family: var(--display); font-weight: 700; font-size: 16px; }
.cur select, .debt input { font-family: var(--display); font-size: 17px; color: var(--ink); background: var(--chalk); border: 2px solid var(--ink); border-radius: 10px; padding: 11px 12px; width: 100%; min-width: 0; }
.cur select { width: auto; }
.debt { display: grid; grid-template-columns: 1.3fr 1fr 0.8fr 1fr 36px; gap: 10px; align-items: end; padding: 14px 0; border-top: 1px solid var(--rule); }
.debt label { display: block; font-family: var(--display); font-weight: 700; font-size: 13.5px; margin-bottom: 5px; color: var(--slate); }
.debt input:focus, .cur select:focus { outline: 3px solid var(--action); outline-offset: 2px; }
.rm { width: 36px; height: 46px; border: none; background: none; font-family: var(--display); font-size: 24px; font-weight: 700; color: var(--slate); cursor: pointer; border-radius: 8px; }
.rm:hover { color: var(--ink); background: var(--chalk); }
.add { margin-top: 14px; font-family: var(--display); font-weight: 700; font-size: 16px; background: none; border: 2px dashed var(--ink); border-radius: 12px; padding: 12px 18px; cursor: pointer; color: var(--ink); }
.add:hover { background: var(--chalk); }
.hint { font-family: var(--display); font-size: 14.5px; color: var(--slate); margin-top: 14px; max-width: none; }
@media (max-width: 720px) {
  .card { padding: 20px 16px; }
  .debt { grid-template-columns: 1fr 1fr; gap: 10px 10px; }
  .debt .f-name { grid-column: 1 / -1; }
  .debt .rm { grid-column: 2; justify-self: end; height: 36px; }
}
.out { margin-top: 26px; max-width: 860px; display: none; }
.out.show { display: block; }
.big { background: var(--navy); color: var(--white); border-radius: 18px; padding: 28px 26px; }
.big .lab { font-family: var(--display); font-weight: 600; font-size: 17px; color: var(--on-navy); }
.big .num { font-family: var(--display); font-weight: 800; font-size: clamp(58px, 15vw, 120px); letter-spacing: -0.055em; line-height: 0.95; margin: 6px 0 10px; overflow-wrap: anywhere; }
.big .sub { font-family: var(--display); font-weight: 600; font-size: 18px; color: var(--mark); }
.gate { background: var(--white); border: 2px solid var(--ink); border-radius: 18px; padding: 26px; margin-top: 16px; }
.gate h3 { font-size: 27px; letter-spacing: -0.03em; line-height: 1.05; margin-bottom: 8px; }
.gate p { color: var(--slate); font-size: 17.5px; margin-bottom: 16px; }
.plan { display: none; margin-top: 16px; }
.plan.show { display: block; }
.rows { border-top: 3px solid var(--ink); }
.rows div { display: grid; grid-template-columns: 1fr auto; gap: 16px; align-items: baseline; padding: 16px 0; border-bottom: 1px solid var(--rule); }
.rows span { color: var(--slate); }
.rows b { font-family: var(--display); font-weight: 800; font-size: clamp(22px, 4.6vw, 30px); letter-spacing: -0.035em; text-align: right; }
.rows .good b { background: var(--mark); padding: 0 0.16em; }
.rows .extra { display: inline-flex; align-items: center; gap: 4px; }
.rows .extra input { width: 7.5em; padding: 4px 8px; font: inherit; font-family: var(--display); font-weight: 700; color: var(--ink); border: 2px solid var(--ink); border-radius: 8px; background: var(--white); }
.plan .note { color: var(--slate); font-size: 16.5px; margin: 10px 0 0; }
.order { list-style: none; counter-reset: o; margin: 8px 0 0; }
.order li { counter-increment: o; display: grid; grid-template-columns: 44px 1fr; gap: 10px; align-items: baseline; padding: 12px 0; border-bottom: 1px solid var(--rule); font-family: var(--display); font-weight: 700; font-size: 18px; }
.order li::before { content: counter(o); font-weight: 800; font-size: 30px; letter-spacing: -0.04em; color: #C92F3A; }
.order small { display: block; font-family: var(--text); font-weight: 400; font-size: 16px; color: var(--slate); }
.plan h3 { font-size: 24px; margin: 30px 0 4px; }
.warn { font-family: var(--display); font-weight: 600; font-size: 16px; background: #FDE7E2; border-left: 5px solid #C92F3A; padding: 12px 14px; border-radius: 0 10px 10px 0; margin-top: 14px; display: none; }
.after { display: flex; flex-wrap: wrap; gap: 14px 22px; align-items: center; margin-top: 26px; }
.steps3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 30px; }
.steps3 div { border: 2px solid var(--ink); border-radius: 16px; padding: 22px; background: var(--chalk); }
.steps3 b { font-family: var(--display); font-weight: 800; font-size: 26px; letter-spacing: -0.035em; display: block; line-height: 1.05; margin-bottom: 6px; }
.steps3 span { color: var(--slate); font-size: 17.5px; }
@media (max-width: 700px) { .steps3 { grid-template-columns: 1fr; } }
footer { padding-bottom: 46px; }
"""
rc = head("../", "The Riba Check: how much riba do you pay? | The Ummah Brief",
          "A free two-minute tool. Enter your debts and see how much interest leaves your account every month, and how to bring it to zero.",
          "https://ummahbrief.com/riba-check/", rc_css)
rc += "\n<!-- All sums run in the visitor's browser. Only the email address is sent (to Formspree, labelled 'Riba Check'). -->\n"
rc += nav("../", "")
rc += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>How much riba do you pay?</h1>
    <p class="lede">You know your monthly payments. This free check shows how much of them is interest, in about two minutes.</p>
  </div>
</header>

<section class="tool">
  <div class="wrap">
    <div class="card">
      <div class="cur"><label for="cur">Currency</label>
        <select id="cur"><option value="$">$ Dollar</option><option value="£">£ Pound</option><option value="AED ">AED Dirham</option><option value="R">R Rand</option><option value="€">€ Euro</option><option value="">Other</option></select>
      </div>
      <div id="debts"></div>
      <button type="button" class="add" id="add">Add another debt</button>
      <p class="hint">Enter each credit card, loan, car finance or overdraft. You can leave your home loan out. The interest rate is the yearly rate on your statement.</p>
      <div class="after" style="margin-top:20px"><button type="button" class="btn btn-act" id="calc">Show my number</button></div>
      <div class="warn" id="err" role="alert"></div>
    </div>

    <div class="out" id="out" aria-live="polite">
      <div class="big">
        <div class="lab">Riba leaving your account every month</div>
        <div class="num" id="perMonth"></div>
        <div class="sub"><span id="perDay"></span> every day. About <span id="perYear"></span> over the next 12 months.</div>
      </div>

      <div class="gate" id="gate">
        <h3>See your way out.</h3>
        <p>Enter your email to see when you will be debt-free, how much riba is still to come, and the order to clear your debts in. Your figures stay on your device. Only your email is sent.</p>
        <form class="row-form" id="gateForm" action="https://formspree.io/f/xnjyanyb" method="POST">
          <input type="email" name="email" placeholder="Your email address" aria-label="Your email address" autocomplete="email" required>
          <input type="hidden" name="source" value="Riba Check">
          <button class="btn btn-act" type="submit">Show my plan</button>
        <label class="tick"><input type="checkbox" name="notify" value='""" + TICK_OFFER + """'><span>Tell me when """ + TICK_OFFER + """ is out.</span></label>
        </form>
        <p class="small" style="margin:12px 0 0">Free. You will also get The Ummah Brief, our free email, every Friday and every morning of Ramadan, and you can unsubscribe anytime. See our <a href="../privacy/">privacy notice</a>.</p>
      </div>

      <div class="plan" id="plan">
        <div class="rows">
          <div><span>Debt-free at your current payments</span><b id="freeNow"></b></div>
          <div><span>Riba still to pay at your current payments</span><b id="ribaNow"></b></div>
          <div class="good"><span>Debt-free if you follow the exit order, with no extra money</span><b id="freeRoll"></b></div>
          <div class="good"><span>Riba that avoids</span><b id="savedRoll"></b></div>
          <div class="good"><span>Debt-free if you also add <span class="extra"><span id="curLab"></span><input id="extra" type="number" inputmode="decimal" min="0" step="any" aria-label="Extra amount each month"></span> a month</span><b id="freePlan"></b></div>
          <div class="good"><span>Riba that avoids</span><b id="saved"></b></div>
        </div>
        <p class="note">Change the extra amount to see how it moves your date. Moving each cleared debt's payment onto the next one saves riba even with no extra money.</p>
        <div class="warn" id="never"></div>
        <h3>Your exit order</h3>
        <p class="lede" style="font-size:18px">Pay the minimum on everything. Put every spare amount on the first debt. When it is gone, move its payment to the next.</p>
        <ol class="order" id="order"></ol>
        <div class="after">
          <a class="btn btn-act" href="../briefs/riba-exit/">See the Riba Exit Brief</a>
          <button type="button" class="btn btn-line" id="share">Share the Riba Check</button>
        </div>
        <p class="small" style="margin-top:14px" id="shareMsg"></p>
      </div>
      <p class="hint">These are estimates based on what you entered. They are general education, not personal financial advice and not a fatwa.</p>
    </div>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>What the check gives you.</h2>
    <div class="steps3">
      <div><b>Your number</b><span>The riba leaving your account each month and each day, and what it adds up to over the next year.</span></div>
      <div><b>Your date</b><span>When you will be debt-free at your current payments.</span></div>
      <div><b>Your order</b><span>Which debt to clear first, and what that saves you.</span></div>
    </div>
  </div>
</section>
"""
rc += footer("../")
rc += """<script>
(function () {
  var wrap = document.getElementById('debts'), n = 0, last = null;
  function row() {
    n++;
    var d = document.createElement('div'); d.className = 'debt';
    d.innerHTML = '<div class="f-name"><label for="n' + n + '">Name it</label><input id="n' + n + '" class="i-name" type="text" placeholder="e.g. Car finance"></div>' +
      '<div><label for="b' + n + '">Balance owed</label><input id="b' + n + '" class="i-bal" type="number" inputmode="decimal" min="0" step="any" placeholder="0"></div>' +
      '<div><label for="r' + n + '">Rate % a year</label><input id="r' + n + '" class="i-rate" type="number" inputmode="decimal" min="0" max="100" step="any" placeholder="0"></div>' +
      '<div><label for="p' + n + '">Monthly payment</label><input id="p' + n + '" class="i-pay" type="number" inputmode="decimal" min="0" step="any" placeholder="0"></div>' +
      '<button type="button" class="rm" aria-label="Remove this debt">&times;</button>';
    d.querySelector('.rm').addEventListener('click', function () { if (wrap.children.length > 1) d.remove(); });
    wrap.appendChild(d);
  }
  row(); row();
  document.getElementById('add').addEventListener('click', function () { if (wrap.children.length < 8) row(); });

  function cur() { return document.getElementById('cur').value; }
  function money(x) { return cur() + Math.round(x).toLocaleString('en-US'); }
  function when(months) {
    if (!isFinite(months)) return 'Never';
    var d = new Date(); d.setMonth(d.getMonth() + months);
    return d.toLocaleString('en-US', { month: 'short', year: 'numeric' });
  }
  function read() {
    var out = [];
    wrap.querySelectorAll('.debt').forEach(function (d, i) {
      var bal = parseFloat(d.querySelector('.i-bal').value), rate = parseFloat(d.querySelector('.i-rate').value), pay = parseFloat(d.querySelector('.i-pay').value);
      if (!(bal > 0)) return;
      out.push({ name: (function (v) { return v && !/^[\\d\\s.,]+$/.test(v) ? v : 'Debt ' + (i + 1); })(d.querySelector('.i-name').value.trim()), bal: bal, rate: rate >= 0 ? rate : 0, pay: pay >= 0 ? pay : 0 });
    });
    return out;
  }
  // Each debt paid on its own, at its own payment.
  function alone(debts) {
    var months = 0, interest = 0, stuck = [];
    debts.forEach(function (d) {
      var b = d.bal, r = d.rate / 1200, m = 0, paid = 0;
      if (d.pay <= b * r + 0.005) { stuck.push(d.name); months = Infinity; return; }
      while (b > 0.005 && m < 1200) { var it = b * r; paid += it; b = b + it - d.pay; m++; }
      interest += paid; if (m > months) months = m;
    });
    return { months: months, interest: interest, stuck: stuck };
  }
  // Exit order: highest rate first. Where rates are equal, the smaller balance goes first.
  function rank(x, y) { return (y.r - x.r) || (x.b - y.b); }
  // Minimums on everything, every spare amount on the first debt in the order, payments roll over.
  function exit(debts, extra) {
    var ds = debts.map(function (d) { return { b: d.bal, r: d.rate / 1200, p: d.pay }; });
    var budget = extra + ds.reduce(function (a, d) { return a + d.p; }, 0), m = 0, interest = 0;
    while (ds.some(function (d) { return d.b > 0.005; }) && m < 1200) {
      var left = budget;
      ds.forEach(function (d) { if (d.b > 0.005) { var it = d.b * d.r; interest += it; d.b += it; } });
      ds.forEach(function (d) { if (d.b > 0.005) { var pay = Math.min(d.p, d.b, left); d.b -= pay; left -= pay; } });
      ds.filter(function (d) { return d.b > 0.005; }).sort(rank).forEach(function (d) { var pay = Math.min(left, d.b); d.b -= pay; left -= pay; });
      m++;
    }
    return { months: m >= 1200 ? Infinity : m, interest: interest };
  }
  function span(months) {
    if (!isFinite(months)) return '';
    var y = Math.floor(months / 12), mo = months % 12;
    return (y ? y + (y === 1 ? ' year' : ' years') : '') + (y && mo ? ' ' : '') + (mo ? mo + (mo === 1 ? ' month' : ' months') : '') || 'under a month';
  }
  document.getElementById('calc').addEventListener('click', function () {
    var err = document.getElementById('err'), debts = read();
    if (!debts.length) { err.textContent = 'Enter at least one debt with a balance.'; err.style.display = 'block'; return; }
    err.style.display = 'none'; last = debts;
    var perMonth = debts.reduce(function (a, d) { return a + d.bal * d.rate / 1200; }, 0);
    document.getElementById('perMonth').textContent = money(perMonth);
    document.getElementById('perDay').textContent = money(perMonth * 12 / 365);
    var year = debts.reduce(function (a, d) { var b = d.bal, r = d.rate / 1200, t = 0; for (var k = 0; k < 12 && b > 0.005; k++) { var it = b * r; t += it; b = b + it - Math.min(d.pay, b + it); } return a + t; }, 0);
    document.getElementById('perYear').textContent = money(year);
    document.getElementById('out').classList.add('show');
    var known = false; try { known = localStorage.getItem('ub_on_list') === '1'; } catch (x) {}
    if (known) document.getElementById('gate').style.display = 'none';
    if (known || document.getElementById('plan').classList.contains('show')) plan();
    document.getElementById('out').scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
  function plan() {
    var debts = last, a = alone(debts), total = debts.reduce(function (x, d) { return x + d.pay; }, 0);
    var box = document.getElementById('extra');
    if (box.value === '' || box.dataset.auto === '1') { box.value = Math.max(Math.round(total * 0.1 / 10) * 10, 10); box.dataset.auto = '1'; }
    var extra = Math.max(parseFloat(box.value) || 0, 0), e = exit(debts, extra), z = exit(debts, 0);
    document.getElementById('curLab').textContent = cur();
    function saving(x) { return isFinite(a.months) && isFinite(x.months) ? money(Math.max(a.interest - x.interest, 0)) : (isFinite(x.months) ? 'All of it' : 'None yet'); }
    document.getElementById('freeRoll').textContent = isFinite(z.months) ? when(z.months) : 'Never';
    document.getElementById('savedRoll').textContent = saving(z);
    document.getElementById('freeNow').textContent = isFinite(a.months) ? when(a.months) : 'Never';
    document.getElementById('ribaNow').textContent = isFinite(a.months) ? money(a.interest) : 'No end';
    document.getElementById('freePlan').textContent = isFinite(e.months) ? when(e.months) : 'Never';
    document.getElementById('saved').textContent = saving(e);
    var nv = document.getElementById('never');
    if (a.stuck.length) { nv.textContent = 'At the payment you entered, this debt never clears because the payment does not cover its interest: ' + a.stuck.join(', ') + '.'; nv.style.display = 'block'; } else nv.style.display = 'none';
    var ol = document.getElementById('order'); ol.innerHTML = '';
    debts.slice().sort(function (x, y) { return rank({ r: x.rate, b: x.bal }, { r: y.rate, b: y.bal }); }).forEach(function (d) {
      var li = document.createElement('li'), div = document.createElement('div'), sm = document.createElement('small');
      div.textContent = d.name; sm.textContent = d.rate + '% a year, costing ' + money(d.bal * d.rate / 1200) + ' a month in riba'; div.appendChild(sm); li.appendChild(div); ol.appendChild(li);
    });
    document.getElementById('plan').classList.add('show');
  }
  document.getElementById('extra').addEventListener('input', function () { this.dataset.auto = '0'; if (last) plan(); });
  document.getElementById('gateForm').addEventListener('submit', async function (ev) {
    ev.preventDefault();
    var form = ev.target, btn = form.querySelector('button'), label = btn.textContent;
    btn.textContent = 'Working it out...'; btn.disabled = true;
    try {
      var res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } });
      if (res.ok) { try { localStorage.setItem('ub_on_list', '1'); } catch (x) {} document.getElementById('gate').style.display = 'none'; plan(); return; }
    } catch (e) {}
    btn.textContent = 'That did not send. Try again'; btn.disabled = false;
    setTimeout(function () { btn.textContent = label; }, 4000);
  });
  document.getElementById('share').addEventListener('click', async function () {
    var data = { title: 'The Riba Check', text: 'I just checked how much riba I pay each month. Have you?', url: 'https://ummahbrief.com/riba-check/' };
    var msg = document.getElementById('shareMsg');
    try {
      if (navigator.share) { await navigator.share(data); return; }
      await navigator.clipboard.writeText(data.text + ' ' + data.url); msg.textContent = 'Link copied. Paste it anywhere.';
    } catch (e) { msg.textContent = 'Share this link: ' + data.url; }
  });
  window.__riba = { alone: alone, exit: exit };
})();
""" + FORM_JS + """
</script>
</body>
</html>
"""
write("riba-check/index.html", rc)

# ───────────────────────── THE LEDGER ─────────────────────────
lg_css = """
.hero { padding: 48px 0 62px; }
.hero h1 { font-size: clamp(46px, 11vw, 104px); line-height: 0.9; letter-spacing: -0.05em; max-width: 9em; }
.hero .lede { margin: 22px 0 0; max-width: 31em; }
.how { list-style: none; counter-reset: s; margin-top: 30px; max-width: 760px; border-top: 3px solid var(--ink); }
.how li { counter-increment: s; display: grid; grid-template-columns: 62px 1fr; gap: 14px; align-items: baseline; padding: 18px 0; border-bottom: 1px solid var(--rule); }
.how li::before { content: counter(s); font-family: var(--display); font-weight: 800; font-size: 44px; letter-spacing: -0.04em; line-height: 0.9; }
.how b { font-family: var(--display); font-weight: 700; font-size: 22px; letter-spacing: -0.02em; display: block; }
.how span { color: var(--slate); }
.form-card { background: var(--white); border: 2px solid var(--ink); border-radius: 18px; padding: 30px; max-width: 760px; margin-top: 30px; }
.field { margin-bottom: 18px; }
.field label, .field legend { display: block; font-family: var(--display); font-weight: 700; font-size: 16px; margin-bottom: 7px; }
.field .tip { font-family: var(--display); font-size: 14px; color: var(--slate); margin: -3px 0 7px; max-width: none; }
.field input[type=text], .field input[type=email], .field textarea, .field select { width: 100%; min-width: 0; font-family: var(--display); font-size: 17px; color: var(--ink); background: var(--chalk); border: 2px solid var(--ink); border-radius: 12px; padding: 13px 15px; }
.field textarea { min-height: 130px; resize: vertical; }
.field input:focus, .field textarea:focus, .field select:focus { outline: 3px solid var(--action); outline-offset: 2px; }
.two { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 16px; }
.check { display: grid; grid-template-columns: 26px 1fr; gap: 10px; align-items: start; font-size: 17px; margin-bottom: 12px; }
.check input { width: 22px; height: 22px; margin-top: 3px; accent-color: #0F1B3D; }
@media (max-width: 700px) { .two { grid-template-columns: 1fr; gap: 0; } .form-card { padding: 22px 18px; } }
footer { padding-bottom: 46px; }
"""
lg = head("../", "The Ledger: send us your money story | The Ummah Brief",
          "Send your real money situation, anonymously. Each week we publish one story with every identifying detail removed, and three steps we would take.",
          "https://ummahbrief.com/ledger/", lg_css)
lg += "\n<!-- Ledger stories arrive in Formspree labelled 'Ledger story'. -->\n"
lg += nav("../", '<a class="btn btn-act btn-sm" href="#send">Send</a>')
lg += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>The Ledger.</h1>
    <p class="lede">Real money stories from Muslim households, published without names. Send us yours, and we may answer it with the three steps we would take.</p>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>How it works.</h2>
    <ol class="how">
      <li><div><b>You send your situation</b><span>Rough numbers are fine. Nobody sees your name or your email.</span></div></li>
      <li><div><b>We choose one story a week</b><span>We remove anything that could identify you and round your numbers into bands.</span></div></li>
      <li><div><b>We publish it with three steps</b><span>On Instagram. You get the reply by email first.</span></div></li>
    </ol>
  </div>
</section>

<section class="white" id="send">
  <div class="wrap">
    <h2>Send your story.</h2>
    <p class="lede">Share only what you are comfortable with. Every field marked optional can be left empty.</p>
    <div class="form-card">
      <form data-ok="#lgOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="Ledger story">
        <div class="field"><label for="l-email">Your email address</label><p class="tip">So we can send you the reply. It is never published.</p><input id="l-email" type="email" name="email" autocomplete="email" required></div>
        <div class="two">
          <div class="field"><label for="l-country">Country</label><input id="l-country" type="text" name="country" autocomplete="country-name" required></div>
          <div class="field"><label for="l-age">Your age</label><select id="l-age" name="age_band" required><option value="">Choose</option><option>18 to 24</option><option>25 to 34</option><option>35 to 44</option><option>45 to 54</option><option>55 or over</option></select></div>
        </div>
        <div class="field"><label for="l-house">Your household</label><select id="l-house" name="household" required><option value="">Choose</option><option>Single</option><option>Married, no children</option><option>Married, with children</option><option>Single parent</option><option>Supporting parents or relatives</option><option>Other</option></select></div>
        <div class="field"><label for="l-income">Household income each month, roughly (optional)</label><p class="tip">Include the currency. We only ever publish a band, never the figure.</p><input id="l-income" type="text" name="income_monthly"></div>
        <div class="field"><label for="l-debts">What you owe (optional)</label><p class="tip">For example: two credit cards, about 4,000 in total. Car finance, 9,000.</p><textarea id="l-debts" name="debts" style="min-height:96px"></textarea></div>
        <div class="field"><label for="l-story">What is happening, in your own words</label><textarea id="l-story" name="story" required></textarea></div>
        <div class="field"><label for="l-q">The one question you most want answered</label><input id="l-q" type="text" name="question" required></div>
        <label class="check"><input type="checkbox" name="consent_publish" value="yes" required><span>You may publish my story with my name, email and anything that could identify me removed.</span></label>
        <label class="check"><input type="checkbox" name="consent_education" value="yes" required><span>I understand the reply is general education, not personal financial advice and not a religious ruling.</span></label>
        <button type="submit" class="btn btn-act btn-block" style="margin-top:8px">Send my story</button>
        <p class="small" style="margin-top:14px">We cannot reply to every story. See our <a href="../privacy/">privacy notice</a> for how your information is handled.</p>
      </form>
      <div class="ok" id="lgOk" role="status">Your story has been received. JazakAllahu khayran for trusting us with it. If we choose it, you will hear from us by email first.</div>
    </div>
  </div>
</section>
"""
lg += footer("../")
lg += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
write("ledger/index.html", lg)

# ───────────────────────── FROM THE GROUND (reader reports for the Friday email) ─────────────────────────
gr = head("../", "Tell the ummah: send us news from where you are | The Ummah Brief",
          "Send news from your country, good or hard. We check it, show you the final words, and share it with Muslims around the world on Friday.",
          "https://ummahbrief.com/ground/", lg_css)
gr += "\n<!-- Reports arrive in Formspree labelled 'From the ground'. Check every one before it is published. -->\n"
gr += nav("../", '<a class="btn btn-act btn-sm" href="#send">Send news</a>')
gr += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>What should the ummah know?</h1>
    <p class="lede">You see things where you live that never reach the news. Send them here. We check them, and on Friday Muslims in other countries read them.</p>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>How it works.</h2>
    <ol class="how">
      <li><div><b>You tell us what is happening</b><span>Something good, something hard, or a link you think more of us should see. A few honest lines are enough, in any language.</span></div></li>
      <li><div><b>We check it and write back</b><span>We may shorten it. You see the final words before anyone else does.</span></div></li>
      <li><div><b>We share it on a Friday</b><span>With the name you choose and your country. Nothing else about you.</span></div></li>
    </ol>
  </div>
</section>

<section class="navy" id="network">
  <div class="wrap">
    <h2>Be the one who tells us about your country.</h2>
    <p class="lede">We are looking for one trusted reader in every country. Once a month, you send a few lines on what life is like there, and sometimes we ask you whether a story is true. You do not need to be a journalist. You need to be honest and careful.</p>
    <p class="small" style="margin-top:18px">It is voluntary, and you can stop whenever you like. We use only the name you choose. Tick the box in the form if this could be you.</p>
  </div>
</section>

<section class="white" id="send">
  <div class="wrap">
    <h2>Send it to us.</h2>
    <p class="lede">Your safety comes first. This is an ordinary web form, not a secret one. If writing to us could put you or anyone else in danger, please do not send it.</p>
    <div class="form-card">
      <form data-ok="#grOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="From the ground">
        <div class="field"><label for="g-email">Your email address</label><p class="tip">So we can show you the final words. It is never published.</p><input id="g-email" type="email" name="email" autocomplete="email" required></div>
        <div class="two">
          <div class="field"><label for="g-name">The name we should use</label><p class="tip">A first name or a made-up one.</p><input id="g-name" type="text" name="publish_name" autocomplete="off" required></div>
          <div class="field"><label for="g-country">Country</label><p class="tip">Leave out your town and street.</p><input id="g-country" type="text" name="country" autocomplete="country-name" required></div>
        </div>
        <div class="field"><label for="g-what">What is happening where you are?</label><textarea id="g-what" name="report" required></textarea></div>
        <div class="field"><label for="g-link">A link, if there is one (optional)</label><input id="g-link" type="url" name="link" inputmode="url" placeholder="https://"></div>
        <div class="field"><label for="g-seen">How do you know?</label><select id="g-seen" name="how_known" required><option value="">Choose</option><option>I live it or saw it myself</option><option>Family or friends told me</option><option>I read or heard about it</option></select></div>
        <div class="field"><label for="g-wish">What do you wish other Muslims knew? (optional)</label><input id="g-wish" type="text" name="wish"></div>
        <label class="check"><input type="checkbox" name="correspondent" value="yes"><span>I would like to write to you regularly from my country. (Optional)</span></label>
        <label class="check"><input type="checkbox" name="consent_publish" value="yes" required><span>Once I have agreed the final words, you may share them in the email and on Instagram, with only the name I chose and my country.</span></label>
        <label class="check"><input type="checkbox" name="adult" value="yes" required><span>I am 18 or older, and I have not included details that could identify or endanger anyone.</span></label>
        <button type="submit" class="btn btn-act btn-block" style="margin-top:8px">Send my news</button>
        <p class="small" style="margin-top:14px">We cannot use every report, and we cannot arrange help or money. If you are in danger, contact local emergency services or an aid organisation near you. See our <a href="../privacy/">privacy notice</a>.</p>
      </form>
      <div class="ok" id="grOk" role="status">We have it. JazakAllahu khayran. If we choose it, we will write to you before anything is shared.</div>
    </div>
  </div>
</section>
"""
gr += footer("../")
gr += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
write("ground/index.html", gr)

# ───────────────────────── THE FAMILY BOOK ─────────────────────────
fb_css = lg_css + """
.hero.sun { background: #F3B33D; color: #3A1430; padding: 50px 0 64px; }
.hero.sun h1 { color: #5E2147; }
.hero.sun .lede { color: #4A2418; margin-bottom: 26px; }
.hero.sun .small { color: #4A2418; margin-top: 16px; }
.hg { display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 60px; align-items: center; }
.hg img { width: 100%; max-width: 340px; height: auto; display: block; box-shadow: 14px 14px 0 #5E2147; }
.chap { display: grid; grid-template-columns: 1fr 1fr; gap: 26px; margin-top: 30px; max-width: 900px; }
.chap img { width: 100%; height: auto; display: block; border: 2px solid var(--ink); }
.std { list-style: none; margin-top: 24px; max-width: 800px; border-top: 3px solid var(--ink); }
.std li { display: grid; grid-template-columns: 34px 1fr; gap: 10px; padding: 14px 0; border-bottom: 1px solid var(--rule); }
.std li::before { content: ''; width: 18px; height: 18px; border-radius: 50%; margin-top: 5px; background: #5E2147; }
.fq { max-width: 800px; margin-top: 24px; border-top: 3px solid var(--ink); }
.fq details { border-bottom: 1px solid var(--rule); padding: 16px 0; }
.fq summary { font-family: var(--display); font-weight: 700; font-size: 20px; cursor: pointer; }
.fq p { margin-top: 10px; }
.plum { background: #5E2147; color: #fff; } .plum .lede, .plum .small { color: #F6E4EE; } .plum .small a { color: #fff; }
.plum .form-card, .plum .form-card .small { color: var(--ink); } .plum .form-card .small a { color: var(--ink); }
@media (max-width: 820px) { .hg { grid-template-columns: 1fr; gap: 38px; } .hg img { max-width: 230px; } .chap { gap: 12px; } }
"""
fb = head("../", "The family book: your parent's stories, in their own voice | The Ummah Brief",
          "They answer ten questions by voice note, in their own language. We turn the answers into a printed book for the grandchildren, with their voice on every chapter.",
          "https://ummahbrief.com/family-book/", fb_css)
fb += "\n<!-- First ten families and later interest arrive in Formspree labelled 'Family book'. Child pilot: 'My Ramadan Book pilot'. The order link is FAMILY_BOOK_URL in gen.py. -->\n"
fb_cta = '<a class="btn btn-act" href="%s">Order a family book</a>' % FAMILY_BOOK_URL if FAMILY_BOOK_URL else '<a class="btn btn-act" href="#ask">Ask for a place</a>'
fb += nav("../", '<a class="btn btn-act btn-sm" href="%s">%s</a>' % (FAMILY_BOOK_URL or "#ask", "Order" if FAMILY_BOOK_URL else "Ask"))
fb += """
<header class="hero sun" id="top">
  <div class="wrap hg">
    <div>
      <h1>Keep their voice.</h1>
      <p class="lede">Your mother, your father or your grandmother answers ten questions by voice note, in their own language. We turn the answers into a printed book your children can read, with their voice on every chapter.</p>
      %(cta)s
      <p class="small">$99 for one printed book. Delivery is added before you pay.</p>
    </div>
    <img src="sample-cover.jpg" alt="Sample cover: Under the neem tree, the stories of Amina Begum" width="600" height="900">
  </div>
</header>

<section>
  <div class="wrap">
    <h2>How it works.</h2>
    <ol class="how">
      <li><div><b>You tell us about them</b><span>Their name, their language and the questions you have always wanted to ask.</span></div></li>
      <li><div><b>They get one question at a time on WhatsApp</b><span>They answer by talking, whenever they like. No typing and no new app.</span></div></li>
      <li><div><b>We write it down and put it into English</b><span>In their way of speaking, not ours. Their own words stay beside it.</span></div></li>
      <li><div><b>Your family checks every page</b><span>Names, places, meaning. Nothing is printed until you approve it.</span></div></li>
      <li><div><b>The book arrives</b><span>Scan the square on any chapter and hear them tell it.</span></div></li>
    </ol>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>Look inside.</h2>
    <p class="lede">This is a sample. Amina and her family are made up, to show you what a chapter feels like.</p>
    <div class="chap">
      <img src="sample-english.jpg" alt="A sample chapter in English, called I never needed a clock" width="600" height="900" loading="lazy">
      <img src="sample-urdu.jpg" alt="The same chapter in Urdu, with a square to scan and hear the recording" width="600" height="900" loading="lazy">
    </div>
    <p style="margin-top:26px"><a class="link" href="family-book-sample.pdf">Open the sample book (PDF)</a></p>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>What you get.</h2>
    <ul class="std">
      <li><span>One printed book with ten chapters, in English and in their own language.</span></li>
      <li><span>Their voice on every chapter, kept online for at least five years.</span></li>
      <li><span>Every recording and a digital copy of the book, sent to you to keep.</span></li>
      <li><span>Extra copies for brothers, sisters and cousins, at a lower price we confirm before you order.</span></li>
    </ul>
    <h2 style="margin-top:50px">Fair questions.</h2>
    <div class="fq">
      <details><summary>Which languages?</summary><p>We start with Urdu, Arabic, Afrikaans and English. Someone in your family needs to speak the language, so they can check our translation. If yours is not here, tell us and we will be honest about whether we can do it well.</p></details>
      <details><summary>How long does it take?</summary><p>About three weeks of questions, a week for your family to check, and then printing and delivery. We tell you a realistic date before you pay.</p></details>
      <details><summary>Do you use AI?</summary><p>Yes. AI tools write down and translate the recordings. A person reads every page, and your family approves the book. We never invent a memory or a word they did not say.</p></details>
      <details><summary>Will anyone else hear the stories?</summary><p>No. The book and the voice pages are for your family. We share a story only if the person who told it gives us separate permission, and it is fine to say no.</p></details>
      <details><summary>What if a question is painful?</summary><p>They can skip it, stop, or come back later. You can also remove any question before we begin.</p></details>
      <details><summary>What if I change my mind?</summary><p>You can cancel for a full refund any time before you approve the book for printing.</p></details>
    </div>
  </div>
</section>

<section class="plum" id="ask">
  <div class="wrap">
    <h2>%(ftitle)s</h2>
    <p class="lede">%(flede)s</p>
    <div class="form-card">
      <form data-ok="#fbOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="Family book">
        <div class="two">
          <div class="field"><label for="f-name">Your first name</label><input id="f-name" type="text" name="name" autocomplete="given-name" required></div>
          <div class="field"><label for="f-email">Your email address</label><input id="f-email" type="email" name="email" autocomplete="email" required></div>
        </div>
        <div class="two">
          <div class="field"><label for="f-who">Whose stories?</label><select id="f-who" name="storyteller" required><option value="">Choose</option><option>My mother</option><option>My father</option><option>A grandparent</option><option>Another relative</option><option>My own</option></select></div>
          <div class="field"><label for="f-lang">Which language do they speak best?</label><input id="f-lang" type="text" name="language" required></div>
        </div>
        <div class="field"><label for="f-q">One thing you have always wanted to ask them (optional)</label><textarea id="f-q" name="question"></textarea></div>
        <button type="submit" class="btn btn-act btn-block">Ask for a place</button>
        <p class="small" style="margin-top:12px">You are not paying anything yet. See our <a href="../privacy/">privacy notice</a>.</p>
      </form>
      <div class="ok" id="fbOk" role="status">JazakAllahu khayran. We will write to you before orders open. Until then, call them and ask that question.</div>
    </div>
  </div>
</section>

<section id="child">
  <div class="wrap">
    <h2>For children: My Ramadan Book.</h2>
    <p class="lede">Your child sends one short voice note a day this Ramadan: what they fasted, what they gave, what made them laugh. After Eid it becomes their own book. We are trying it with five families this year, free, and asking them to tell us honestly what to fix.</p>
    <div class="form-card">
      <form data-ok="#mrOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="My Ramadan Book pilot">
        <div class="two">
          <div class="field"><label for="m-email">Parent's email address</label><input id="m-email" type="email" name="email" autocomplete="email" required></div>
          <div class="field"><label for="m-age">Child's age</label><select id="m-age" name="child_age" required><option value="">Choose</option><option>5 or 6</option><option>7 or 8</option><option>9 or 10</option><option>11 or 12</option></select></div>
        </div>
        <label class="check"><input type="checkbox" name="parent" value="yes" required><span>I am the child's parent or guardian, and I will send the voice notes myself.</span></label>
        <button type="submit" class="btn btn-act btn-block">Ask to join the five</button>
        <p class="small" style="margin-top:12px">Please don't tell us your child's name here. We never contact children. <a href="../privacy/">Privacy</a></p>
      </form>
      <div class="ok" id="mrOk" role="status">Thank you. We will write to five families before Ramadan begins, insha'Allah, and tell everyone else when the book opens.</div>
    </div>
  </div>
</section>
""" % {"cta": fb_cta,
       "ftitle": "Order yours." if FAMILY_BOOK_URL else "The first ten families.",
       "flede": "Ready now? Use the order button at the top. Have a question first? Send it here." if FAMILY_BOOK_URL else "We are making ten books first, carefully, before we open to everyone. Tell us about yours."}
fb += footer("../")
fb += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
write("family-book/index.html", fb)

# ───────────────────────── LETTERS FIRST (the Qaida app idea: interest page and demo) ─────────────────────────
lf_css = lg_css + """
.hero.yel { background: #FFC93C; color: #241C52; } .hero.yel h1 { color: #241C52; } .hero.yel .lede { color: #3A3073; margin-bottom: 26px; }
"""
lf = head("../", "Letters first: five minutes of Qaida before the tablet opens | The Ummah Brief",
          "An app we are testing. Your child practises five Arabic letters aloud, then their tablet opens. Try the demo and tell us if your family would use it.",
          "https://ummahbrief.com/letters-first/", lf_css)
lf += "\n<!-- Interest arrives in Formspree labelled 'Letters first'. The demo is /letters-first/demo/. -->\n"
lf += nav("../", '<a class="btn btn-act btn-sm" href="demo/">Try it</a>')
lf += """
<header class="hero yel" id="top">
  <div class="wrap">
    <h1>Letters first. Then the tablet.</h1>
    <p class="lede">Your child taps a game. The tablet asks for five letters of Qaida first. They listen, they say them, and it opens. You hear how they did.</p>
    <a class="btn btn-act" href="demo/">Try the demo</a>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>What this is, honestly.</h2>
    <ol class="how">
      <li><div><b>It is an idea with a demo</b><span>The app does not exist yet. The demo cannot lock a real tablet, and it uses a computer voice where a qualified teacher's recording will be.</span></div></li>
      <li><div><b>It helps a teacher, it does not replace one</b><span>It gets the practice done at home. It never tells your child they are wrong.</span></div></li>
      <li><div><b>We build it only if families want it</b><span>So your answer below matters.</span></div></li>
    </ol>
  </div>
</section>

<section class="white" id="tell">
  <div class="wrap">
    <h2>Would your family use it?</h2>
    <div class="form-card">
      <form data-ok="#lfOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="Letters first">
        <div class="field"><label for="l-email">Parent's email address</label><input id="l-email" type="email" name="email" autocomplete="email" required></div>
        <div class="field"><label for="l-hard">What is hardest about getting your child to practise at home?</label><textarea id="l-hard" name="hardest" required></textarea></div>
        <div class="two">
          <div class="field"><label for="l-dev">What does your child use?</label><select id="l-dev" name="device" required><option value="">Choose</option><option>iPad or iPhone</option><option>Android tablet or phone</option><option>Both</option><option>No device of their own</option></select></div>
          <div class="field"><label for="l-pay">What would be a fair price a month?</label><input id="l-pay" type="text" name="fair_price"></div>
        </div>
        <button type="submit" class="btn btn-act btn-block">Tell us, and join the list</button>
        <p class="small" style="margin-top:12px">Please leave out your child's name. See our <a href="../privacy/">privacy notice</a>.</p>
      </form>
      <div class="ok" id="lfOk" role="status">Thank you. We read every answer. If we build it, you will hear first, insha'Allah.</div>
    </div>
  </div>
</section>
"""
lf += footer("../")
lf += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
write("letters-first/index.html", lf)

# ───────────────────────── THE RIZQ CIRCLE ─────────────────────────
CIRCLE_MONTHS = [
    ("Month 1", "The freeze", "Stop new riba coming in, and put every debt in order, with the Riba Exit Brief."),
    ("Month 2", "The pause", "Learn to stop before the words come out, with the Anger Brief."),
    ("Month 3", "What they copy", "Build contentment, giving and good character at home, with the Raising Children Brief."),
    ("Month 4", "Your wasiyyah", "Start your Islamic will, with the Wasiyyah Brief."),
    ("Month 5", "Tie your camel", "Do what is yours to do and let go of the rest, with the Worry Brief."),
    ("Month 6", "The first call", "Take one step back to a relative, with the Family Ties Brief."),
    ("Month 7", "The money talk", "Talk about money with your spouse without a fight, with the Marriage Money Brief."),
    ("Month 8", "Carrying loss", "Find steady ground after losing someone, with the Grief Brief."),
    ("Month 9", "Their turn", "Care for your parents with kindness, with the Parents Brief."),
    ("Month 10", "Guard the tongue", "Seven days without gossip, then three weeks of keeping it, with the Tongue Brief."),
    ("Month 11", "Purify and plan", "Work out your zakat before Ramadan, with the Zakat Brief."),
    ("Ramadan", "Rest and worship", "No new tasks. A light plan for the month, so you can give it to Allah."),
]
circle_css = """
.hero { padding: 54px 0 70px; overflow: hidden; }
.chero { display: grid; grid-template-columns: minmax(0,1fr) 380px; gap: 56px; align-items: center; }
.hero h1 { font-size: clamp(50px, 10vw, 104px); line-height: 0.9; letter-spacing: -0.05em; }
.hero .lede { margin: 22px 0 26px; max-width: 30em; }
.kick { font-family: var(--display); font-weight: 700; color: #FFD84D; margin-bottom: 12px; }
.emerald { background: #0E6B4F; color: #fff; }
.emerald p, .emerald .lede { color: #E6F5EE; }
.emerald .small { color: #BFE3D2; }
.big-sleeve { width: 100%; transform: rotate(3deg); }
.big-sleeve .ti { font-size: 44px; }
.big-sleeve .ar { font-size: 120px; top: 64px; right: 28px; }
.compare { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 30px; }
.compare > div { border: 2px solid var(--ink); border-radius: 18px; padding: 26px; background: var(--white); }
.compare > div.best { border-color: #0E6B4F; box-shadow: 0 0 0 4px rgba(14,107,79,0.15); }
.compare h3 { font-size: 24px; letter-spacing: -0.025em; }
.compare .amt { font-family: var(--display); font-weight: 800; font-size: 44px; letter-spacing: -0.04em; margin: 8px 0 14px; }
.compare ul { list-style: none; }
.compare li { padding: 9px 0; border-top: 1px solid var(--rule); }
.compare li.no { color: var(--slate); text-decoration: line-through; text-decoration-thickness: 1px; }
.gets { list-style: none; margin-top: 26px; border-top: 3px solid var(--ink); }
.gets li { display: grid; grid-template-columns: 240px 1fr; gap: 24px; padding: 20px 0; border-bottom: 1px solid var(--rule); align-items: baseline; }
.gets b { font-family: var(--display); font-weight: 800; font-size: 22px; letter-spacing: -0.02em; line-height: 1.1; }
.gets span { color: var(--slate); }
.year { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 14px; margin-top: 28px; }
.year > div { background: var(--white); border-radius: 14px; padding: 18px 18px 16px; border-top: 5px solid #0E6B4F; }
.year .m { font-family: var(--display); font-weight: 700; font-size: 14px; color: var(--slate); }
.year h3 { font-size: 20px; letter-spacing: -0.02em; margin: 4px 0 6px; line-height: 1.1; }
.year p { font-size: 16px; color: var(--slate); margin: 0; }
.flow { list-style: none; counter-reset: s; margin-top: 26px; max-width: 780px; border-top: 3px solid #fff; }
.flow li { counter-increment: s; display: grid; grid-template-columns: 62px 1fr; gap: 14px; padding: 18px 0; border-bottom: 1px solid rgba(255,255,255,0.25); align-items: baseline; }
.flow li::before { content: counter(s); font-family: var(--display); font-weight: 800; font-size: 40px; line-height: 0.9; color: #FFD84D; }
.flow b { font-family: var(--display); font-weight: 700; font-size: 21px; display: block; color: #fff; }
.plans { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 28px; }
.plan { background: var(--white); border: 2px solid var(--ink); border-radius: 18px; padding: 28px; display: flex; flex-direction: column; }
.plan.best { border-color: #0E6B4F; box-shadow: 0 0 0 4px rgba(14,107,79,0.15); }
.plan .tag { font-family: var(--display); font-weight: 700; font-size: 14px; color: #0E6B4F; min-height: 20px; }
.plan h3 { font-size: 26px; letter-spacing: -0.025em; margin-top: 4px; }
.plan .amt { font-family: var(--display); font-weight: 800; font-size: 56px; letter-spacing: -0.05em; line-height: 1; margin: 12px 0 6px; }
.plan .amt span { font-size: 20px; letter-spacing: -0.01em; color: var(--slate); }
.plan ul { list-style: none; margin: 14px 0 22px; flex: 1; }
.plan li { padding: 9px 0; border-top: 1px solid var(--rule); }
.plan .btn { width: 100%; }
.faq { margin-top: 26px; max-width: 800px; border-top: 3px solid var(--ink); }
.faq details { border-bottom: 1px solid var(--rule); padding: 16px 0; }
.faq summary { font-family: var(--display); font-weight: 700; font-size: 20px; cursor: pointer; letter-spacing: -0.015em; }
.faq details p { margin: 10px 0 0; color: var(--slate); max-width: 40em; }
.join { background: var(--white); border: 2px solid var(--ink); border-radius: 18px; padding: 30px; max-width: 760px; margin-top: 26px; }
.join select, .join input[type=email] { width: 100%; font-family: var(--display); font-size: 17px; color: var(--ink); background: var(--chalk); border: 2px solid var(--ink); border-radius: 12px; padding: 13px 15px; margin-bottom: 14px; }
.join label { display: block; font-family: var(--display); font-weight: 700; margin-bottom: 7px; }
@media (max-width: 860px) {
  .chero { grid-template-columns: 1fr; gap: 26px; } .big-sleeve { max-width: 250px; order: -1; } .big-sleeve .ti { font-size: 28px; } .big-sleeve .ar { font-size: 70px; top: 46px; right: 16px; }
  .compare, .plans { grid-template-columns: 1fr; } .gets li { grid-template-columns: 1fr; gap: 6px; } .year { grid-template-columns: 1fr 1fr; } .join { padding: 22px 18px; }
}
@media (max-width: 520px) { .year { grid-template-columns: 1fr; } }
footer { padding-bottom: 46px; }
"""
months_html = "".join('<div><div class="m">%s</div><h3>%s</h3><p>%s</p></div>' % m for m in CIRCLE_MONTHS)
ci = head("../", "The Rizq Circle: every Brief, and a plan to live it | The Ummah Brief",
          "For the price of one Brief, every Brief. A four-week plan each month, answers to your questions, and one membership for your whole household. $9 a month.",
          "https://ummahbrief.com/circle/", circle_css)
ci += """
<!-- EDIT POINTS: when the Circle opens, paste the two Systeme checkout links below.
     While they are empty, every button sends people to the waiting list. -->
"""
ci += nav("../", '<a class="btn btn-act btn-sm js-join" href="#join">Join the list</a>')
ci += """
<header class="hero emerald" id="top">
  <div class="wrap chero">
    <div>
      <p class="kick">Membership from The Ummah Brief</p>
      <h1>The Rizq Circle.</h1>
      <p class="lede">For the price of one Brief, every Brief. A new one most months, a four-week plan to put it into practice, and answers to your questions. Rizq is more than money: it is your children, your peace and your time too.</p>
      <a class="btn btn-act js-join" href="#join">Join the waiting list</a>
      <p class="small" style="margin-top:14px">$9 a month, or $79 a year with The Rizq Code included. Cancel anytime.</p>
    </div>
    <div class="sleeve big-sleeve" style="--c:#0A5640;--t:#FFFFFF" aria-hidden="true"><span class="no">Membership</span><span class="ar" lang="ar" style="color:#FFD84D">حلقة</span><span class="ti">The Rizq Circle</span></div>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>For the price of one Brief.</h2>
    <p class="lede">A Brief solves one problem, once. The Circle keeps solving them, month after month.</p>
    <div class="compare">
      <div><h3>One Brief</h3><div class="amt">$9 once</div><ul><li>One audio Brief and its action sheet</li><li class="no">Every other Brief</li><li class="no">A plan every month</li><li class="no">Your questions answered</li><li class="no">Your whole household</li></ul></div>
      <div class="best"><h3>The Rizq Circle</h3><div class="amt">$9 a month</div><ul><li>Every Brief, and each new one</li><li>A four-week plan every month</li><li>Your questions answered every month</li><li>The member tools</li><li>Your whole household</li></ul></div>
    </div>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>What members get.</h2>
    <ul class="gets">
      <li><b>Every Brief</b><span>The full library of audio Briefs, each with its action sheet and transcript, and every new Brief the day it comes out.</span></li>
      <li><b>The monthly plan</b><span>One focus, taken from a Brief, with a four-week checklist. Small enough to finish, big enough to matter.</span></li>
      <li><b>The monthly Ask</b><span>Send us your questions. Once a month we answer the most common ones in writing, for members. Faith questions are checked with a scholar first.</span></li>
      <li><b>Member tools</b><span>The riba exit tracker, the zakat worksheet and the household budget sheet, ready to fill in.</span></li>
      <li><b>One household, one price</b><span>Your spouse joins on the same membership. A home changes when everyone in it is on the same plan.</span></li>
    </ul>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>A year in the Circle.</h2>
    <p class="lede">Twelve months, twelve focuses, across money, home and heart.</p>
    <div class="year">""" + months_html + """</div>
    <p class="small" style="margin-top:16px">Planned focuses. The order may change as new Briefs are released.</p>
  </div>
</section>

<section class="emerald">
  <div class="wrap">
    <h2>How a month works.</h2>
    <ol class="flow">
      <li><div><b>The first of the month</b><span>The month's focus arrives: a Brief to listen to and a four-week checklist.</span></div></li>
      <li><div><b>Weeks one to three</b><span>One small task a week. Most take less than half an hour.</span></div></li>
      <li><div><b>Week four</b><span>A check-in, and your chance to send questions for the Ask.</span></div></li>
      <li><div><b>The Ask</b><span>Answers to members' most common questions, in one email.</span></div></li>
    </ol>
  </div>
</section>

<section class="white" id="plans">
  <div class="wrap">
    <h2>Choose how you pay.</h2>
    <div class="plans">
      <div class="plan"><div class="tag"></div><h3>Monthly</h3><div class="amt">$9<span> a month</span></div><ul><li>Everything in the Circle</li><li>Your whole household</li><li>Cancel anytime</li></ul><a class="btn btn-line js-buy" data-plan="monthly" href="#join">Join monthly</a></div>
      <div class="plan best"><div class="tag">Best value: save $29</div><h3>Yearly</h3><div class="amt">$79<span> a year</span></div><ul><li>Everything in the Circle</li><li>The Rizq Code included, yours to keep ($39 on its own)</li><li>Your whole household</li></ul><a class="btn btn-act js-buy" data-plan="yearly" href="#join">Join yearly</a></div>
    </div>
    <p class="small" style="margin-top:16px">Paid securely through PayPal. Not for you? Email us within 14 days of your first payment for a full refund. Already bought a Brief? Your first month is free.</p>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>Questions.</h2>
    <div class="faq">
      <details><summary>Can I cancel?</summary><p>Yes, at any time, from your PayPal account or by emailing salaam@ummahbrief.com. You keep access until the end of the period you paid for.</p></details>
      <details><summary>What happens to the Briefs if I leave?</summary><p>Briefs are part of the membership, so access ends when it ends. If you joined yearly, The Rizq Code is yours to keep.</p></details>
      <details><summary>Is this financial advice?</summary><p>No. Everything in the Circle is general education for Muslim households. It is not personal financial advice, not therapy and not a fatwa. For your own situation, speak to a qualified professional and a scholar you trust.</p></details>
      <details><summary>Who answers the questions?</summary><p>The Ummah Brief team. Questions about rulings are checked with a scholar before we answer, and we never give a personal ruling.</p></details>
      <details><summary>Is it private?</summary><p>Yes. Your questions are answered without your name, and we never share your details with anyone.</p></details>
      <details><summary>I am not in debt. Is it for me?</summary><p>Yes. Debt is one month of the year. The rest is anger, children, your will, worry, family ties, marriage, grief, parents, the tongue and zakat.</p></details>
    </div>
  </div>
</section>

<section class="white" id="join">
  <div class="wrap">
    <h2>Join the waiting list.</h2>
    <p class="lede">The Circle opens on Monday 22 March, after Eid, insha\'Allah. People on the list hear first, and get the first week to join.</p>
    <div class="join">
      <form data-ok="#joinOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="Rizq Circle waiting list">
        <input type="hidden" name="plan_interest" id="planInterest" value="">
        <label for="j-email">Your email address</label>
        <input id="j-email" type="email" name="email" autocomplete="email" required>
        <label for="j-help">What would help you most this year?</label>
        <select id="j-help" name="most_help" required><option value="">Choose one</option><option>Getting out of riba debt</option><option>Getting zakat right</option><option>Starting my Islamic will</option><option>Anger at home</option><option>Raising my children</option><option>Worry</option><option>Marriage</option><option>Grief</option><option>Mending family ties</option></select>
        <button type="submit" class="btn btn-act btn-block">Join the waiting list</button>
        <p class="small" style="margin-top:12px">One email when the Circle opens, plus the Friday email. Unsubscribe anytime. <a href="../privacy/">Privacy</a></p>
      </form>
      <div class="ok" id="joinOk" role="status">You are on the list. You will hear first when the Circle opens, insha'Allah.</div>
    </div>
  </div>
</section>
"""
ci += footer("../")
ci += """<script>
// EDIT POINTS: paste the Systeme checkout links here when the Circle opens.
var CIRCLE_MONTHLY_URL = '';
var CIRCLE_YEARLY_URL = '';
(function () {
  var open = CIRCLE_MONTHLY_URL && CIRCLE_YEARLY_URL;
  document.querySelectorAll('.js-buy').forEach(function (a) {
    var url = a.dataset.plan === 'yearly' ? CIRCLE_YEARLY_URL : CIRCLE_MONTHLY_URL;
    if (open) { a.href = url; }
    else { a.addEventListener('click', function () { document.getElementById('planInterest').value = a.dataset.plan; }); }
  });
  if (open) {
    document.querySelectorAll('.js-join').forEach(function (a) { a.href = '#plans'; a.textContent = a.classList.contains('btn-sm') ? 'Join' : 'Join the Circle'; });
    var j = document.getElementById('join'); if (j) j.style.display = 'none';
  }
})();
""" + FORM_JS + "</script>\n</body>\n</html>\n"
write("circle/index.html", ci)

# ───────────────────────── SPONSOR THE NEWSLETTER ─────────────────────────
sp_css = lg_css + """
.std { list-style: none; margin-top: 24px; max-width: 800px; border-top: 3px solid var(--ink); }
.std li { display: grid; grid-template-columns: 34px 1fr; gap: 10px; padding: 14px 0; border-bottom: 1px solid var(--rule); }
.std li::before { content: ''; width: 18px; height: 18px; border-radius: 50%; margin-top: 5px; background: #0E6B4F; }
.std.no li::before { background: #C92F3A; }
.slots { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 26px; max-width: 900px; }
.slots > div { background: var(--white); border: 2px solid var(--ink); border-radius: 18px; padding: 24px; }
.slots h3 { font-size: 22px; letter-spacing: -0.02em; }
.slots p { color: var(--slate); margin: 8px 0 0; }
@media (max-width: 700px) { .slots { grid-template-columns: 1fr; } }
"""
spg = head("../", "Sponsor the Friday email | The Ummah Brief",
           "Reach Muslim households who are working on their money, through one clearly labelled sponsor in The Ummah Brief's Friday email.",
           "https://ummahbrief.com/sponsor/", sp_css)
spg += "\n<!-- Sponsor enquiries arrive in Formspree labelled 'Sponsor enquiry'. -->\n"
spg += nav("../", '<a class="btn btn-act btn-sm" href="#enquire">Enquire</a>')
spg += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>Sponsor the Friday email.</h1>
    <p class="lede">Every Friday, Muslim households open one short email from us: a reflection, a real money story and one link. Each issue carries at most one sponsor, clearly labelled, and only one we would be comfortable recommending to our own family.</p>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>Who reads it.</h2>
    <p class="lede">Practising Muslims, mostly working adults with families, who want their money to be halal and in order. They found us through our free tools, our Briefs and The Ledger. We share current subscriber numbers, open rates and clicks with every serious enquiry.</p>
    <p class="lede">Sponsorship opens once the list passes 2,500 readers. Register your interest now and we will contact you then.</p>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>What we say yes to.</h2>
    <ul class="std">
      <li><span>Products and services a Muslim household can use with a clear conscience: books, courses, tools, food, clothing, travel, education.</span></li>
      <li><span>Muslim-owned businesses, especially small ones.</span></li>
      <li><span>Islamic will-writing, charities with transparent accounts, and halal services with independent shariah certification.</span></li>
    </ul>
    <h2 style="margin-top:44px">What we always say no to.</h2>
    <ul class="std no">
      <li><span>Anything built on riba: loans, credit cards, buy now pay later, interest-bearing accounts.</span></li>
      <li><span>Speculation and gambling, including crypto trading schemes and "get rich" offers.</span></li>
      <li><span>Multi-level marketing and income promises.</span></li>
      <li><span>Anything we would not recommend to our own family.</span></li>
    </ul>
    <p class="small" style="margin-top:16px">Financial products are considered only with independent shariah certification and the right regulatory permissions, and may still be declined.</p>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>The two placements.</h2>
    <div class="slots">
      <div><h3>The main sponsor</h3><p>One per issue. A short paragraph in our voice, a link, and the label "Sponsor". Priced per issue, based on the current list size.</p></div>
      <div><h3>The classified</h3><p>Up to two short lines near the end of the email, for small Muslim businesses. A lower price, the same standards.</p></div>
    </div>
    <p class="small" style="margin-top:16px">Rates start from about $25 for every 1,000 subscribers, per issue. We never share readers' details with sponsors, and a sponsor never buys our opinion.</p>
  </div>
</section>

<section class="white" id="enquire">
  <div class="wrap">
    <h2>Enquire.</h2>
    <div class="form-card">
      <form data-ok="#spOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="Sponsor enquiry">
        <div class="two">
          <div class="field"><label for="s-name">Your name</label><input id="s-name" type="text" name="name" autocomplete="name" required></div>
          <div class="field"><label for="s-email">Email address</label><input id="s-email" type="email" name="email" autocomplete="email" required></div>
        </div>
        <div class="field"><label for="s-biz">Business and website</label><input id="s-biz" type="text" name="business" required></div>
        <div class="field"><label for="s-what">What you would like to promote</label><textarea id="s-what" name="offer" required></textarea></div>
        <div class="field"><label for="s-cert">Shariah certification, if relevant (optional)</label><input id="s-cert" type="text" name="certification"></div>
        <button type="submit" class="btn btn-act btn-block">Send enquiry</button>
      </form>
      <div class="ok" id="spOk" role="status">Thank you. We reply to every enquiry within five working days.</div>
    </div>
  </div>
</section>
"""
spg += footer("../")
spg += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
if SPONSOR_ON:
    write("sponsor/index.html", spg)


# ───────────────────────── THE RAMADAN MONEY PACK ─────────────────────────
rp_css = circle_css + """
html, body { overflow-x: clip; }
.navy .kick { color: #FFD84D; }
.hero.navy .season { font-size: clamp(80px, 13vw, 150px); }
.inside { display: grid; grid-template-columns: repeat(4, minmax(0,1fr)); gap: 16px; margin-top: 28px; }
.inside > div { background: var(--white); border-radius: 16px; padding: 14px 14px 18px; border: 2px solid var(--ink); }
.inside .sleeve { box-shadow: none; margin-bottom: 14px; }
.inside .sleeve .ti { font-size: 21px; } .inside .sleeve .ar { font-size: 44px; top: 34px; right: 14px; }
.inside h3 { font-size: 20px; letter-spacing: -0.02em; line-height: 1.1; }
.inside p { font-size: 16px; color: var(--slate); margin: 6px 0 0; }
.weeks { list-style: none; margin-top: 26px; max-width: 820px; border-top: 3px solid var(--ink); }
.weeks li { display: grid; grid-template-columns: 200px 1fr; gap: 20px; padding: 18px 0; border-bottom: 1px solid var(--rule); align-items: baseline; }
.weeks b { font-family: var(--display); font-weight: 800; font-size: 21px; letter-spacing: -0.02em; }
.weeks span { color: var(--slate); }
.pack-buy { color: var(--ink); background: var(--white); border: 2px solid var(--ink); border-radius: 18px; padding: 30px; max-width: 620px; margin-top: 26px; }
.pack-buy .amt { font-family: var(--display); font-weight: 800; font-size: 64px; letter-spacing: -0.05em; line-height: 1; }
@media (max-width: 980px) { .inside { grid-template-columns: 1fr 1fr; } }
@media (max-width: 560px) { .inside { grid-template-columns: 1fr; } .weeks li { grid-template-columns: 1fr; gap: 4px; } .pack-buy { padding: 22px 18px; } }
"""
INSIDE = [
    ("#1D3FCB", "#FFFFFF", "Framework", "رزق", "The Rizq Code", "The complete halal wealth framework: 60 pages, with the Audit Checklist, the Pathway Workbook and the 30-Day Action Plan.", True),
    ("#C92F3A", "#FFFFFF", "Brief 01", "ربا", "Riba Exit", "The Riba Exit Brief: about 18 minutes of audio with a clear order of steps for leaving interest-bearing debt, and its action sheet.", False),
    ("#EDE3D1", "#0E1630", "Planner", "زاد", "Ramadan Money Planner", "Thirty days on one page each: your zakat questions, a sadaqah plan for the last ten nights, iftar spending and an Eid budget.", False),
]
inside_html = "".join('<div><div class="sleeve" style="--c:%s;--t:%s" aria-hidden="true"><span class="no">%s</span><span class="ar" lang="ar"%s>%s</span><span class="ti">%s</span></div><h3>%s</h3><p>%s</p></div>' % (c, t, no, ' style="color:#FFD84D"' if y else '', ar, ti, ti if ti != "Riba Exit" else "The Riba Exit Brief", d) for c, t, no, ar, ti, d, y in INSIDE)

rp = head("../", "The Ramadan Money Pack | The Ummah Brief",
          "Enter Ramadan with your money in order: The Rizq Code, with the Riba Exit Brief and the Ramadan Money Planner included. $39.",
          "https://ummahbrief.com/ramadan/", rp_css)
rp += """
<!-- EDIT POINT: paste the Systeme checkout link for the pack into RAMADAN_PACK_URL at the bottom of this page.
     While it is empty, the buttons send people to the waiting list. -->
"""
rp += nav("../", '<a class="btn btn-act btn-sm js-join" href="#join">Join the list</a>')
rp += """
<header class="hero navy" id="top">
  <div class="wrap chero">
    <div>
      <span class="season" lang="ar" aria-hidden="true">رمضان</span>
      <h1>Ramadan, with a plan.</h1>
      <p class="lede">The Ramadan Money Pack puts your money in order before the month begins: your zakat worked out, your sadaqah planned, your riba on its way out, and an Eid budget decided before Eid.</p>
      <a class="btn btn-act js-join" href="#join">Join the waiting list</a>
      <p class="small" style="margin-top:14px">$39 once. Opens Monday 25 January, two weeks before Ramadan, insha'Allah.</p>
    </div>
    <div class="fan" aria-hidden="true">
      <div class="sleeve s1" style="--c:#C92F3A;--t:#FFFFFF"><span class="no">Brief 01</span><span class="ar" lang="ar">ربا</span><span class="ti">Riba Exit</span></div>
      <div class="sleeve s2" style="--c:#EDE3D1;--t:#0E1630"><span class="no">Planner</span><span class="ar" lang="ar">زاد</span><span class="ti">Ramadan Money Planner</span></div>
      <div class="sleeve s3" style="--c:#1D3FCB;--t:#FFFFFF"><span class="no">Framework</span><span class="ar" lang="ar" style="color:#FFD84D">رزق</span><span class="ti">The Rizq Code</span></div>
    </div>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>Three things, one price.</h2>
    <p class="lede">Each of these is sold on its own. For Ramadan, they come together.</p>
    <div class="inside">""" + inside_html + """</div>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>How the month goes.</h2>
    <ul class="weeks">
      <li><b>Before Ramadan</b><span>Take the Rizq Audit. Listen to the Riba Exit Brief and stop new riba coming in.</span></li>
      <li><b>Days 1 to 10</b><span>Choose your zakat date and list what you own. Take your questions to a scholar you trust.</span></li>
      <li><b>Days 11 to 20</b><span>Work out your zakat and plan your sadaqah, including the last ten nights.</span></li>
      <li><b>The last ten nights</b><span>Give as you planned. Decide your Eid budget before Eid arrives.</span></li>
      <li><b>After Eid</b><span>Start The Rizq Code's 30-Day Action Plan.</span></li>
    </ul>
  </div>
</section>

<section class="navy" id="buy">
  <div class="wrap">
    <h2>The Ramadan Money Pack.</h2>
    <div class="pack-buy">
      <div class="amt">$39</div>
      <p style="color:var(--slate);margin:10px 0 18px">The Rizq Code, with the Riba Exit Brief and the Ramadan Money Planner included. Bought one by one, they come to $55.</p>
      <a class="btn btn-act btn-block js-buy" href="#join">Get the pack</a>
      <p class="small" style="margin-top:12px;color:var(--slate)">Paid securely through PayPal. 30-day money-back guarantee. Available until Eid al-Fitr.</p>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>Questions.</h2>
    <div class="faq">
      <details><summary>I already have The Rizq Code or a Brief.</summary><p>Then you may not need the pack. Brief buyers can get The Rizq Code for $27, from the email that came with the Brief.</p></details>
      <details><summary>Will it tell me exactly how much zakat I owe?</summary><p>It walks you through the questions and the sums. Where scholars differ, such as on pensions, shares or the nisab, it tells you to ask a scholar you trust. It is general education, not a fatwa.</p></details>
      <details><summary>Is there a printed planner?</summary><p>The planner in the pack is a PDF you can print or fill in on screen. A printed edition is planned for Amazon. The Library page has the link as soon as it is out.</p></details>
    </div>
  </div>
</section>

<section class="white" id="join">
  <div class="wrap">
    <h2>Join the waiting list.</h2>
    <p class="lede">The pack opens on Monday 25 January. People on the list hear first.</p>
    <div class="join">
      <form data-ok="#joinOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="Ramadan pack waiting list">
        <label for="r-email">Your email address</label>
        <input id="r-email" type="email" name="email" autocomplete="email" required>
        <label for="r-help">What do you most want in order before Ramadan?</label>
        <select id="r-help" name="most_help" required><option value="">Choose one</option><option>My zakat</option><option>Getting out of riba debt</option><option>A sadaqah plan</option><option>An Eid budget</option><option>All of it</option></select>
        <button type="submit" class="btn btn-act btn-block">Join the waiting list</button>
        <p class="small" style="margin-top:12px">One email when the pack opens, plus the Friday email. Unsubscribe anytime. <a href="../privacy/">Privacy</a></p>
      </form>
      <div class="ok" id="joinOk" role="status">You are on the list. You will hear first when the pack opens, insha'Allah.</div>
    </div>
  </div>
</section>
"""
rp += footer("../")
rp += """<script>
// EDIT POINT: paste the Systeme checkout link for the Ramadan Money Pack here on opening day.
var RAMADAN_PACK_URL = '';
(function () {
  if (!RAMADAN_PACK_URL) return;
  document.querySelectorAll('.js-buy').forEach(function (a) { a.href = RAMADAN_PACK_URL; });
  document.querySelectorAll('.js-join').forEach(function (a) { a.href = '#buy'; a.textContent = a.classList.contains('btn-sm') ? 'Get the pack' : 'Get the pack for $39'; });
  var j = document.getElementById('join'); if (j) j.style.display = 'none';
  document.querySelectorAll('.hero .small').forEach(function (p) { p.textContent = '$39 once. Available until Eid al-Fitr.'; });
})();
""" + FORM_JS + "</script>\n</body>\n</html>\n"
# the fan styles live in home_css; reuse them here
rp = rp.replace("</style>", """
.fan { position: relative; aspect-ratio: 1 / 1.02; }
.fan .sleeve { position: absolute; width: 50%; }
.fan .sleeve .ti { font-size: clamp(17px, 1.9vw, 23px); }
.fan .sleeve .ar { font-size: clamp(32px, 3.6vw, 48px); top: 32px; right: 12px; }
.fan .s1 { left: 0; top: 0; transform: rotate(-5deg); }
.fan .s2 { left: 52%; top: 3%; transform: rotate(4deg); }
.fan .s3 { left: 26%; top: 51%; transform: rotate(3deg); }
.fan .s4 { left: 53%; top: 52%; transform: rotate(-4deg); }
.season { font-family: 'Amiri Words', serif; color: #FFD84D; line-height: 1.1; direction: rtl; display: block; margin-bottom: 4px; }
@media (max-width: 860px) { .fan { max-width: 340px; order: -1; } }
</style>""", 1)
write("ramadan/index.html", rp)

# ───────────────────────── PARTNERS (AFFILIATES) ─────────────────────────
pa_css = lg_css + """
.rates { list-style: none; margin-top: 26px; max-width: 820px; border-top: 3px solid var(--ink); }
.rates li { display: grid; grid-template-columns: 1fr auto; gap: 20px; padding: 18px 0; border-bottom: 1px solid var(--rule); align-items: baseline; }
.rates b { font-family: var(--display); font-weight: 800; font-size: 22px; letter-spacing: -0.02em; }
.rates em { font-style: normal; font-family: var(--display); font-weight: 800; font-size: 26px; letter-spacing: -0.03em; }
.rates span { display: block; color: var(--slate); font-size: 16px; margin-top: 2px; }
.std { list-style: none; margin-top: 24px; max-width: 800px; border-top: 3px solid var(--ink); }
.std li { display: grid; grid-template-columns: 34px 1fr; gap: 10px; padding: 14px 0; border-bottom: 1px solid var(--rule); }
.std li::before { content: ''; width: 18px; height: 18px; border-radius: 50%; margin-top: 5px; background: #0E6B4F; }
.std.no li::before { background: #C92F3A; }
"""
pa = head("../", "Become a partner | The Ummah Brief",
          "Recommend The Ummah Brief to your audience and earn a commission. For individual Muslim creators online.",
          "https://ummahbrief.com/partners/", pa_css)
pa += "\n<!-- Partner applications arrive in Formspree labelled 'Partner application'. -->\n"
pa += nav("../", '<a class="btn btn-act btn-sm" href="#apply">Apply</a>')
pa += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>Become a partner.</h1>
    <p class="lede">If your audience is Muslim and wants to do better at home, with money, with family or with themselves, recommend what we make and earn from every sale. We give you the images, the captions and a free copy of everything, so you only recommend what you have seen.</p>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>What you earn.</h2>
    <ul class="rates">
      <li><div><b>A single Brief</b><span>Our $9 audio Briefs. You keep almost all of it</span></div><em>90%</em></li>
      <li><div><b>The Ramadan Money Pack</b><span>$49, from 25 January to Eid al-Fitr</span></div><em>40%</em></li>
      <li><div><b>The Rizq Code</b><span>$39</span></div><em>50%</em></li>
      <li><div><b>The family book</b><span>$20 for every $99 book, once orders open to everyone</span></div><em>$20</em></li>
      <li><div><b>The Rizq Circle</b><span>Of every payment, for as long as the member stays</span></div><em>30%</em></li>
    </ul>
    <p class="small" style="margin-top:16px">Commissions are paid through Systeme after each product's refund period ends. For the family book, that is once the book has gone to print.</p>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>Who this is for.</h2>
    <ul class="std">
      <li><span>Individual creators online: Instagram, TikTok, YouTube, podcasts and newsletters.</span></li>
      <li><span>An audience that trusts you on marriage, parenting, wellbeing, money or deen. Size matters less than trust.</span></li>
      <li><span>People who will use the product first and recommend it honestly.</span></li>
    </ul>
    <h2 style="margin-top:44px">The rules.</h2>
    <ul class="std no">
      <li><span>Always say you earn from the link.</span></li>
      <li><span>No promises of income, savings or results.</span></li>
      <li><span>No religious rulings. Where one is needed, point people to a scholar they trust.</span></li>
      <li><span>No paid ads on our name, and no posting in groups or spaces where it is not welcome.</span></li>
      <li><span>We work with individuals only, not masjids, schools, companies or organisations.</span></li>
    </ul>
  </div>
</section>

<section id="apply">
  <div class="wrap">
    <h2>Apply.</h2>
    <p class="lede">We reply to every application within five working days. If it is a fit, you get your link, a free copy of everything and the partner kit.</p>
    <div class="form-card">
      <form data-ok="#paOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="Partner application">
        <div class="two">
          <div class="field"><label for="p-name">Your name or creator name</label><input id="p-name" type="text" name="name" required></div>
          <div class="field"><label for="p-email">Email address</label><input id="p-email" type="email" name="email" autocomplete="email" required></div>
        </div>
        <div class="field"><label for="p-link">Your main channel (link)</label><input id="p-link" type="text" name="channel" required></div>
        <div class="field"><label for="p-size">Roughly how many people follow you there?</label><select id="p-size" name="audience" required><option value="">Choose one</option><option>Under 5,000</option><option>5,000 to 20,000</option><option>20,000 to 100,000</option><option>Over 100,000</option></select></div>
        <div class="field"><label for="p-why">What does your audience come to you for?</label><textarea id="p-why" name="about" required></textarea></div>
        <label class="check"><input type="checkbox" name="agrees_rules" value="yes" required><span>I will follow the rules above.</span></label>
        <button type="submit" class="btn btn-act btn-block">Send application</button>
        <p class="small" style="margin-top:12px"><a href="../privacy/">Privacy</a></p>
      </form>
      <div class="ok" id="paOk" role="status">Thank you. We reply to every application within five working days.</div>
    </div>
  </div>
</section>
"""
pa += footer("../")
pa += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
write("partners/index.html", pa)

# ───────────────────────── THE LIBRARY (books on Amazon) ─────────────────────────
# EDIT POINT: add each book when it goes live. Leave url empty for "coming soon".
LIBRARY = [
    ("#EDE3D1", "#0E1630", "Planner", "زاد", "The Ramadan Money Planner", "Thirty days of zakat questions, a sadaqah plan, iftar spending and an Eid budget. Paperback.", ""),
    ("#2F7FD1", "#FFFFFF", "For children", "صدقة", "My Ramadan Giving Journal", "A daily giving and good-deeds journal for children aged 6 to 10. Paperback.", ""),
]
li_css = lg_css + """
html, body { overflow-x: clip; }
.books { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 20px; margin-top: 28px; }
.books > div { background: var(--white); border: 2px solid var(--ink); border-radius: 16px; padding: 14px 14px 20px; display: flex; flex-direction: column; }
.books .sleeve { box-shadow: none; aspect-ratio: 0.78; margin-bottom: 14px; }
.books .sleeve .ti { font-size: 26px; } .books .sleeve .ar { font-size: 56px; top: 40px; right: 16px; }
.books h3 { font-size: 21px; letter-spacing: -0.02em; line-height: 1.1; }
.books p { font-size: 16px; color: var(--slate); margin: 6px 0 16px; flex: 1; }
.books .soon-tag { font-family: var(--display); font-weight: 700; font-size: 15px; color: var(--slate); }
@media (max-width: 900px) { .books { grid-template-columns: 1fr 1fr; } }
@media (max-width: 560px) { .books { grid-template-columns: 1fr; } }
"""
books_html = ""
for c, t, no, ar, ti, d, url in LIBRARY:
    act = '<a class="btn btn-line" href="%s" rel="noopener">See it on Amazon</a>' % url if url else '<span class="soon-tag">Coming soon, insha\'Allah</span>'
    books_html += '<div><div class="sleeve" style="--c:%s;--t:%s" aria-hidden="true"><span class="no">%s</span><span class="ar" lang="ar">%s</span><span class="ti">%s</span></div><h3>%s</h3><p>%s</p>%s</div>' % (c, t, no, ar, ti, ti, d, act)
lib = head("../", "The Ummah Brief Library | Planners and journals for Muslim households",
           "Printed planners and journals from The Ummah Brief, sold on Amazon. Each one comes with a free bonus.",
           "https://ummahbrief.com/library/", li_css)
lib += "\n<!-- EDIT POINT: the LIBRARY list in gen.py. Bonus signups arrive in Formspree labelled 'Library bonus'. -->\n"
lib += nav("../", '<a class="btn btn-act btn-sm" href="#bonus">Free bonus</a>')
lib += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>The Library.</h1>
    <p class="lede">Printed planners and journals for Muslim households, to keep on the kitchen table rather than in a phone. Sold on Amazon. Every book comes with a free bonus from us.</p>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>The books.</h2>
    <div class="books">""" + books_html + """</div>
  </div>
</section>

<section class="white" id="bonus">
  <div class="wrap">
    <h2>Claim your free bonus.</h2>
    <p class="lede">Bought one of our books? Enter your email and we will send the bonus pages that go with it: printable worksheets and the free guide.</p>
    <div class="form-card">
      <form data-ok="#bOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="Library bonus">
        <div class="field"><label for="b-book">Which book?</label><select id="b-book" name="book" required><option value="">Choose one</option>""" + "".join("<option>%s</option>" % b[4] for b in LIBRARY) + """</select></div>
        <div class="field"><label for="b-email">Your email address</label><input id="b-email" type="email" name="email" autocomplete="email" required></div>
        <button type="submit" class="btn btn-act btn-block">Send my bonus</button>
        <p class="small" style="margin-top:12px">You will also get the Friday email. Unsubscribe anytime. <a href="../privacy/">Privacy</a></p>
      </form>
      <div class="ok" id="bOk" role="status">Done. Your bonus is on its way to your inbox.</div>
    </div>
  </div>
</section>
"""
lib += footer("../")
lib += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
if LIBRARY_ON:
    write("library/index.html", lib)

# A short address to print inside every book: ummahbrief.com/bonus
if LIBRARY_ON:
    write("bonus/index.html", """<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>Your free bonus | The Ummah Brief</title>
<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=/library/#bonus"><link rel="canonical" href="https://ummahbrief.com/library/#bonus"></head>
<body><p><a href="/library/#bonus">Claim your free bonus</a></p></body></html>
""")

print("pages written")


# ───────────────────────── THE 30 MORNINGS (sign-up page) ─────────────────────────
tm_css = MORNING_CSS + """
.hero { padding: 54px 0 72px; }
.hero h1 { font-size: clamp(48px, 11.5vw, 116px); line-height: 0.92; letter-spacing: -0.05em; max-width: 8em; }
.hero .lede { margin: 26px 0 30px; max-width: 31em; }
.hero .small { margin-top: 16px; }
.letter { background: var(--white); border: 2px solid var(--ink); border-radius: 16px; padding: 34px; max-width: 720px; margin-top: 30px; }
.letter h3 { font-size: clamp(27px, 5vw, 38px); letter-spacing: -0.035em; line-height: 1.04; margin-bottom: 16px; }
.letter p { margin-bottom: 16px; }
.letter h4 { font-family: var(--display); font-weight: 800; font-size: 18px; letter-spacing: -0.01em; margin: 24px 0 5px; }
.letter .from { font-family: var(--display); font-weight: 600; font-size: 15px; color: var(--slate); }
.parts { border-top: 3px solid var(--ink); margin-top: 32px; max-width: 860px; }
.parts div { display: grid; grid-template-columns: 250px 1fr; gap: 24px; align-items: baseline; padding: 20px 0; border-bottom: 1px solid var(--rule); }
.parts dt { font-family: var(--display); font-weight: 800; font-size: 24px; letter-spacing: -0.03em; line-height: 1.05; }
.parts dd { color: var(--slate); }
@media (max-width: 700px) { .parts div { grid-template-columns: 1fr; gap: 6px; } .letter { padding: 24px 20px; } }
"""
tm = head("../", "Thirty mornings, one ummah | A free Ramadan email", "A free email every morning of Ramadan, from a different place in the ummah each day: a short story, one dua and one question for your table at iftar.",
          "https://ummahbrief.com/30-mornings/", tm_css)
tm += nav("../", '<a class="btn btn-act btn-sm" href="#join">Join free</a>')
tm += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>Thirty mornings. One ummah.</h1>
    <p class="lede">Every morning of Ramadan, one short email takes you somewhere else in the ummah. Read it after Fajr. Talk about it at iftar. Free, for you and everyone at your table.</p>
    %(top)s
    <p class="small">Starts on the first day of Ramadan, expected around 8 February 2027. The Friday email comes until then.</p>
  </div>
</header>

<section class="white">
  <div class="wrap">
    <h2>Where we are going.</h2>
    <p class="lede">From the night the moon is sighted to the last fast. The places may change as people write in to share their own.</p>
    %(grid)s
  </div>
</section>

<section>
  <div class="wrap">
    <h2>What a morning looks like.</h2>
    <div class="letter">
      <p class="from">Morning 1, Cape Town</p>
      <h3>The people who wait for the moon</h3>
      <p>On the 29th evening of the month, families in Cape Town pack flasks and blankets and drive to the sea.</p>
      <p>At Three Anchor Bay they stand facing west with the maan kykers, the moon watchers. There is about half an hour between the sun going down and the moon following it. Somewhere in that half hour, Ramadan begins, or it does not.</p>
      <h4>At your table tonight</h4>
      <p>Who taught you to look for the moon? If nobody did, who will you take outside to look for the next one?</p>
      <h4>One small thing</h4>
      <p style="margin-bottom:0">Before you sleep, step outside and find the moon with someone younger than you.</p>
    </div>
    <dl class="parts">
      <div><dt>One place</dt><dd>What it looks, sounds and tastes like there. Checked, with sources.</dd></div>
      <div><dt>One dua</dt><dd>In Arabic and in English, with where it comes from. Checked by a scholar.</dd></div>
      <div><dt>One question</dt><dd>For your table at iftar. Children can answer it too.</dd></div>
      <div><dt>One small thing</dt><dd>Something you can do that day, in a few minutes.</dd></div>
    </dl>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <h2>Is your morning one of the thirty?</h2>
    <p class="lede">We are looking for people who will tell us what Ramadan is like where they live. A few honest lines are enough, in any language.</p>
    <p style="margin-top:26px"><a class="btn btn-line" href="voices/">Share your morning</a></p>
  </div>
</section>

<section class="navy" id="join">
  <div class="wrap">
    <h2>Come and sit with us.</h2>
    <p class="lede" style="margin-bottom:26px">Free, and nothing to buy to take part.</p>
    %(end)s
    <p class="small" style="margin-top:14px">Unsubscribe anytime. Here is our <a href="../privacy/">privacy notice</a>.</p>
  </div>
</section>
""" % {"top": news_form("../", "mornings-top"), "end": news_form("../", "mornings-end"), "grid": morning_grid()}
tm += footer("../")
tm += '<div class="sticky" id="sticky"><a class="btn btn-act btn-block" href="#join">Join free</a></div>\n<script>%s%s</script>\n</body>\n</html>\n' % (sticky_js("#join"), FORM_JS)
write("30-mornings/index.html", tm)

# ───────────────────────── WELCOME (after signing up: the ask to invite) ─────────────────────────
INVITE = "Assalamu alaikum. I joined a free Ramadan email that visits a different part of the ummah every morning: a short story, a dua and a question for iftar. Join me? https://ummahbrief.com/30-mornings/"
import urllib.parse
we_css = """
.hero { padding: 56px 0 70px; }
.hero h1 { font-size: clamp(48px, 12vw, 112px); line-height: 0.92; letter-spacing: -0.05em; }
.hero .lede { margin: 24px 0 0; max-width: 30em; }
.msg { background: var(--white); border: 2px solid var(--ink); border-radius: 16px; padding: 22px 24px; max-width: 640px; margin: 28px 0 20px; font-size: 19px; }
.acts { display: flex; flex-wrap: wrap; gap: 12px; }
@media (max-width: 560px) { .acts .btn { width: 100%; } }
footer { padding-bottom: 46px; }
"""
we = head("../../", "You are in | The Ummah Brief", "Welcome to The Ummah Brief.", "https://ummahbrief.com/30-mornings/welcome/", we_css).replace('<meta name="color-scheme" content="light">', '<meta name="color-scheme" content="light">\n<meta name="robots" content="noindex">')
we += nav("../../", "")
we += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>You are in.</h1>
    <p class="lede">JazakAllahu khayran. Your next email comes on Friday, and every morning once Ramadan begins. If you can't find it, look in your spam or promotions folder and move it to your inbox.</p>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>Who would you like beside you?</h2>
    <p class="lede">Thirty mornings are better with company. Send this to one person you will share an iftar with, near or far.</p>
    <p class="msg" id="msg">%(invite)s</p>
    <div class="acts">
      <a class="btn btn-act" href="https://wa.me/?text=%(enc)s" rel="noopener">Send on WhatsApp</a>
      <button class="btn btn-line" type="button" id="copy">Copy the message</button>
    </div>
    %(ref)s
  </div>
</section>
%(journal)s
<section class="white">
  <div class="wrap">
    <h2>One of the thirty could be yours.</h2>
    <p class="lede">Tell us what Ramadan is like where you live. A few honest lines are enough.</p>
    <p style="margin-top:26px"><a class="btn btn-line" href="../voices/">Share your morning</a></p>
  </div>
</section>
""" % {"invite": INVITE, "enc": urllib.parse.quote(INVITE),
       "ref": '<p style="margin-top:22px"><a class="link" href="%s">Get your own invitation link and see your gifts</a></p>' % REFERRAL_URL if REFERRAL_URL else "",
       "journal": """
<section class="navy"><div class="wrap"><h2>For the children at your table.</h2><p class="lede">My Ramadan Giving Journal: one page a day to draw, colour and give. For ages 6 to 10. Print it at home, free.</p><p style="margin-top:26px"><a class="btn btn-act" href="%s">Open the journal</a></p></div></section>
""" % JOURNAL_URL if JOURNAL_URL else ""}
we += footer("../../")
we += """<script>%s
document.getElementById('copy').addEventListener('click', function () {
  var b = this, text = document.getElementById('msg').textContent;
  function done(ok) { b.textContent = ok ? 'Copied' : 'Press and hold the message to copy'; setTimeout(function () { b.textContent = 'Copy the message'; }, 3000); }
  if (navigator.clipboard) { navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); }); } else { done(false); }
});
</script>
</body>
</html>
""" % FORM_JS
write("30-mornings/welcome/index.html", we)

# ───────────────────────── SHARE YOUR MORNING (voices) ─────────────────────────
vo = head("../../", "Share your morning | The Ummah Brief", "Tell us what Ramadan is like where you live. We are choosing thirty places for thirty mornings.",
          "https://ummahbrief.com/30-mornings/voices/", lg_css)
vo += "\n<!-- Arrives in Formspree labelled '30 mornings voice'. Check every one, and get the person's yes on the final words, before it is used. -->\n"
vo += nav("../../", '<a class="btn btn-act btn-sm" href="#send">Share</a>')
vo += """
<header class="hero navy" id="top">
  <div class="wrap">
    <h1>Share your morning.</h1>
    <p class="lede">What is Ramadan like where you live? Tell us in a few lines, and Muslims in other countries may read it before their fast begins.</p>
  </div>
</header>

<section>
  <div class="wrap">
    <h2>How it works.</h2>
    <ol class="how">
      <li><div><b>You answer three small questions</b><span>In any language. It does not need to be well written. It needs to be true.</span></div></li>
      <li><div><b>We write back</b><span>You see the final words first. Nothing goes out until you say yes.</span></div></li>
      <li><div><b>Your place becomes a morning</b><span>With the name you choose. We send you the date, so you can share it with the people in it.</span></div></li>
    </ol>
  </div>
</section>

<section class="white" id="send">
  <div class="wrap">
    <h2>Tell us.</h2>
    <p class="lede">If writing to us could put you or anyone else in danger, please do not send it.</p>
    <div class="form-card">
      <form data-ok="#voOk" action="https://formspree.io/f/xnjyanyb" method="POST">
        <input type="hidden" name="source" value="30 mornings voice">
        <div class="field"><label for="v-hear">What would I hear, smell or see in your street just before iftar?</label><textarea id="v-hear" name="street" required></textarea></div>
        <div class="field"><label for="v-table">What is on your table, and who taught you to make it?</label><textarea id="v-table" name="table"></textarea></div>
        <div class="field"><label for="v-moment">Tell us about one small Ramadan moment you still think about.</label><textarea id="v-moment" name="moment" required></textarea></div>
        <div class="two">
          <div class="field"><label for="v-name">The name we should use</label><p class="tip">A first name or a made-up one.</p><input id="v-name" type="text" name="publish_name" autocomplete="off" required></div>
          <div class="field"><label for="v-place">City and country</label><p class="tip">Leave out your street.</p><input id="v-place" type="text" name="place" required></div>
        </div>
        <div class="field"><label for="v-email">Your email address</label><p class="tip">So we can show you the final words. It is never published.</p><input id="v-email" type="email" name="email" autocomplete="email" required></div>
        <label class="check"><input type="checkbox" name="consent_publish" value="yes" required><span>You may share the words I approve in the email, on the website and on Instagram, with only the name I chose and my place.</span></label>
        <label class="check"><input type="checkbox" name="adult" value="yes" required><span>I am 18 or older, and I have not included details that could identify or endanger anyone.</span></label>
        <button type="submit" class="btn btn-act btn-block" style="margin-top:8px">Send my morning</button>
        <p class="small" style="margin-top:14px">We cannot use every one, but we read every one. See our <a href="../../privacy/">privacy notice</a>.</p>
      </form>
      <div class="ok" id="voOk" role="status">We have it. JazakAllahu khayran. If we choose it, we will write to you before anything is shared.</div>
    </div>
  </div>
</section>
"""
vo += footer("../../")
vo += "<script>%s</script>\n</body>\n</html>\n" % FORM_JS
write("30-mornings/voices/index.html", vo)
