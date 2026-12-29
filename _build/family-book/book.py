import qrcode, qrcode.image.svg, io, base64, os
from playwright.sync_api import sync_playwright
F='/home/claude/ummahbrief/fonts/'
def b(p,m): return f"data:{m};base64,"+base64.b64encode(open(p,'rb').read()).decode()
q=qrcode.QRCode(border=0,error_correction=qrcode.constants.ERROR_CORRECT_M);q.add_data('https://ummahbrief.com/family-book/');q.make()
m=q.get_matrix();n=len(m)
qr=f'<svg viewBox="0 0 {n} {n}" class="qr">'+''.join(f'<rect x="{x}" y="{y}" width="1.02" height="1.02"/>' for y,r in enumerate(m) for x,v in enumerate(r) if v)+'</svg>'
import random;random.seed(4)
def leaf(x,y,a,s,c): return f'<path transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s:.2f})" d="M0 0C10 -13 34 -15 52 0C34 11 12 11 0 0Z" fill="{c}"/>'
lv=''
for i in range(330):
    import math
    t=random.random()*math.pi*2;r=random.random()**.55
    x=310+math.cos(t)*r*285;y=250+math.sin(t)*r*185
    lv+=leaf(x,y,random.randint(0,359),random.uniform(.55,1.05),random.choice(['#3F7A4A','#2F6440','#5C9A57','#7DB368','#2A5638']))
TREE=f'''<svg viewBox="0 0 620 640" class="tree" preserveAspectRatio="xMidYMax slice"><rect width="620" height="640" fill="#F3B33D"/><circle cx="488" cy="150" r="62" fill="#FFE3A0"/>
<rect y="478" width="620" height="162" fill="#C9683C"/><rect y="478" width="620" height="14" fill="#A9502B"/>
<path d="M292 560C300 470 288 400 262 330L300 350L306 250L330 350L378 300C346 380 346 470 356 560Z" fill="#5A3524"/><path d="M330 350L378 300C346 380 346 470 356 560L332 560C330 480 326 420 330 350Z" fill="#432617"/>{lv}
<g fill="none" stroke="#5A3524" stroke-width="9" stroke-linecap="round"><path d="M70 560V612M238 560V612M92 540V575M218 540V575"/></g><path d="M58 552H250L232 532H80Z" fill="#F7EBD3"/><path d="M58 552H250V564H58Z" fill="#8A4B2B"/>
<path d="M80 532H128L122 520H92Z" fill="#7A2E5D"/><g><rect x="446" y="560" width="34" height="42" rx="9" fill="#7A2E5D"/><rect x="452" y="548" width="22" height="14" rx="4" fill="#5E2147"/></g></svg>'''
css=f'''@font-face{{font-family:D;src:url({b(F+'bricolage-grotesque.woff2','font/woff2')});font-weight:200 800}}@font-face{{font-family:N;src:url({b(F+'newsreader.woff2','font/woff2')});font-weight:200 800}}@font-face{{font-family:U;src:url({b('NotoNastaliqUrdu.ttf','font/ttf')})}}
@page{{size:6in 9in;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font:14.6pt/1.6 N,serif;color:#33211A}}
.p{{width:6in;height:9in;position:relative;overflow:hidden;break-after:page;background:#FFF9EE;padding:.8in .75in}}
h1,h2,h3,.d{{font-family:D,sans-serif;letter-spacing:-.03em;line-height:1.05}}
.cover{{background:#F3B33D;padding:.62in .6in}}.cover h1{{font-size:44pt;font-weight:800;color:#5E2147;max-width:4.7in}}.cover p{{font:600 13pt/1.35 D;color:#5A3524;margin-top:.14in}}
.tree{{position:absolute;left:0;right:0;bottom:0;width:100%;height:6.0in;margin-bottom:.36in}}
.tag{{position:absolute;bottom:0;left:0;right:0;padding:.1in .6in .13in;background:#5E2147;color:#FFF3DA;font:600 9.5pt/1.3 D}}
h2{{font-size:25pt;font-weight:800;color:#5E2147;margin-bottom:.22in}}.p p+p{{margin-top:.13in}}.s{{font:500 9.5pt/1.45 D;color:#7B5A48}}
.fo{{position:absolute;bottom:.42in;left:.75in;right:.75in;display:flex;justify-content:space-between}}
.big{{font:500 22pt/1.35 N;color:#5E2147}}
.ur{{font:17.5pt/2.35 U;direction:rtl;text-align:right}}
.listen{{display:grid;grid-template-columns:1.15in 1fr;gap:.24in;align-items:center;margin-top:.22in;border-top:1.5pt solid #C9683C;padding-top:.22in}}.qr{{width:1.15in;height:1.15in;fill:#33211A}}
.dark{{background:#5E2147;color:#FFF3DA}}.dark h2{{color:#F3B33D}}.dark .s{{color:#E6C8DA}}
ol{{padding-left:.25in}}li{{margin-bottom:.09in}}'''
fo=lambda n:f'<div class="fo s"><span>Sample. Amina and her family are made up.</span><span>{n}</span></div>'
pages=[f'<div class="p cover"><h1>Under the neem tree</h1><p>The stories of Amina Begum,<br>told in her own voice to her grandchildren</p>{TREE}<div class="tag">Sample book. Amina and her family are made up to show you the idea.</div></div>',
f'''<div class="p"><h2>How this book was made</h2><p>Between January and February, Amina Begum answered ten questions from her grandson Yusuf. She was in Lahore. He was in London.</p><p>She didn't write anything down. She spoke, in Urdu, into her phone, usually after Asr with a cup of tea beside her.</p><p>Each chapter gives her story in English, then her own words in Urdu. Scan the square on the page and you will hear her tell it herself.</p><p>Her daughter Sana checked every line.</p>{fo(2)}</div>''',
f'''<div class="p"><p class="s">Question 1. What was your home like when you were ten?</p><h2 style="margin-top:.12in">I never needed a clock</h2><p>When I was ten, we lived in the old city of Lahore. There was a neem tree in our courtyard, and in summer we all slept beneath it.</p><p>My mother rose before Fajr. It was the sound of her reciting that told me morning was near. I never needed a clock.</p><p class="big" style="margin-top:.42in">“It was the sound of her reciting that told me morning was near.”</p>{fo(3)}</div>''',
f'''<div class="p"><p class="s">In her own words</p><p class="ur" lang="ur" style="margin-top:.1in">جب میں دس سال کی تھی تو ہم لاہور کے اندرون شہر میں رہتے تھے۔ ہمارے صحن میں نیم کا ایک درخت تھا، اور گرمیوں میں ہم سب اسی کے نیچے سوتے تھے۔</p><p class="ur" lang="ur">میری امّاں فجر سے پہلے اٹھ جاتی تھیں۔ ان کی تلاوت کی آواز ہی سے مجھے پتا چلتا تھا کہ صبح ہونے والی ہے۔ مجھے کبھی گھڑی کی ضرورت نہیں پڑی۔</p><div class="listen">{qr}<div><h3 style="font-size:15pt;color:#5E2147">Hear her tell it</h3><p class="s" style="margin-top:.06in">In a real book, this square plays her recording. In this sample it opens our page.</p></div></div>{fo(4)}</div>''',
f'''<div class="p"><h2>The ten questions</h2><ol><li>What was your home like when you were ten?</li><li>Who taught you to pray, and what do you remember of it?</li><li>What was the first Ramadan you fasted like?</li><li>What did your mother or father always say?</li><li>How did you come to marry?</li><li>What was the hardest year, and what carried you through it?</li><li>Tell us about a journey you will never forget.</li><li>What did you worry about that never happened?</li><li>What do you want your grandchildren to know about money, work and people?</li><li>What du'a do you make for this family?</li></ol><p class="s" style="margin-top:.2in">Each family can change any question, and skip any that hurts.</p>{fo(5)}</div>''',
f'''<div class="p dark"><h2>Whose voice would you give anything to keep?</h2><p>Ten questions, sent on WhatsApp. They answer in the language they dream in. We write it, your family checks it, and it comes back as a printed book with their voice on every chapter.</p><p style="margin-top:.4in" class="d"><b style="font-size:19pt;color:#F3B33D">ummahbrief.com/family-book</b></p><p class="s" style="position:absolute;bottom:.5in;left:.75in;right:.75in">The Ummah Brief. We use AI tools to write down and translate each recording. A person checks every page, and your family approves the book before it is printed.</p></div>''']
html=f'<!DOCTYPE html><meta charset=utf-8><title>Under the neem tree: sample family book</title><style>{css}</style>'+''.join(pages)
open('book.html','w').write(html)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=br.new_page(viewport={'width':576,'height':864},device_scale_factor=2)
    pg.goto('file://'+os.path.abspath('book.html'));pg.wait_for_timeout(500);pg.pdf(path='Family-Book-sample.pdf',prefer_css_page_size=True,print_background=True)
    for i in range(6): pg.locator('.p').nth(i).screenshot(path=f'pg{i+1}.png')
    br.close()
