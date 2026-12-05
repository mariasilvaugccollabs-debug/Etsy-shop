"""Delivery PDF (template link + instructions) for each whimsical card."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
CARDS = {
    "merry_little_christmas": ("Merry Little Christmas", "https://canva.link/rmaqviach5733yr", "1 photo on the front, 3 on the back"),
    "tis_the_season": ("'Tis the Season", "https://canva.link/mwqmtelm5vh1iz7", "1 photo on the front, 3 on the back"),
    "merry_and_cozy": ("Merry &amp; Cozy", "https://canva.link/yya3zlfryv1507j", "1 photo on the front, 2 on the back"),
}
CSS = """*{box-sizing:border-box;margin:0;padding:0}body{font-family:Montserrat,sans-serif;color:#234A35}
.pg{width:816px;height:1056px;position:relative;overflow:hidden;background:#FBF6EF;page-break-after:always}
.frame{position:absolute;inset:28px;border:2px solid #C9A45C;border-radius:20px}
.script{font-family:'Dancing Script',cursive;color:#B3122E;font-weight:600;line-height:1.1}
.serif{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500}
.caps{font-weight:600;letter-spacing:.16em;text-transform:uppercase}
.btn{display:inline-block;background:#B3122E;color:#fff;text-decoration:none;border-radius:999px;font-weight:600;letter-spacing:.14em;font-size:19px;padding:20px 44px}
.step{display:flex;margin-bottom:20px}.num{flex:none;width:38px;height:38px;border-radius:50%;background:#B3122E;color:#fff;font-weight:600;font-size:17px;display:flex;align-items:center;justify-content:center;margin-right:18px}
.txt{font-size:15.5px;line-height:1.55}h2{font-family:'Dancing Script',cursive;color:#B3122E;font-weight:600;font-size:38px;margin:0 0 14px}
@page{size:8.5in 11in;margin:0}"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@600&family=Cormorant+Garamond:ital,wght@1,500&family=Montserrat:wght@500;600&display=block" rel="stylesheet">'
for n, (name, link, photos) in CARDS.items():
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="pg"><div class="frame"></div>
 <div style="position:absolute;left:80px;right:80px;top:90px;text-align:center">
  <div class="caps" style="font-size:14px;color:#C9A45C">Thank you for your purchase</div>
  <div class="script" style="font-size:70px;margin-top:12px">{name}</div>
  <div class="serif" style="font-size:23px;margin-top:6px">Editable Christmas Photo Card · 5x7 · {photos}</div>
  <div style="margin-top:40px"><a class="btn" href="{link}">ACCESS YOUR TEMPLATE</a></div>
  <div style="font-size:13px;margin-top:14px">or copy this link: <a href="{link}" style="color:#B3122E">{link}</a></div>
 </div>
 <div style="position:absolute;left:110px;right:110px;top:440px">
  <h2>How to edit your card</h2>
  <div class="step"><div class="num">1</div><div class="txt">Click <b>Access your template</b>. Log in to Canva or create a <b>free account</b>.</div></div>
  <div class="step"><div class="num">2</div><div class="txt">Click <b>Use template</b>. A copy opens in your own Canva account.</div></div>
  <div class="step"><div class="num">3</div><div class="txt">Replace the photos: go to <b>Uploads</b>, upload your photo and <b>drag it onto the sample photo</b>. Double-click a photo to adjust the crop.</div></div>
  <div class="step"><div class="num">4</div><div class="txt">Double-click any text to edit the greeting, names, year and message.</div></div>
  <div class="step"><div class="num">5</div><div class="txt">Every little doodle (bows, stars, ornaments) is a separate element: move, resize, recolour or delete it.</div></div>
  <div class="step"><div class="num">6</div><div class="txt">Click <b>Share → Download</b>: <b>PDF Print</b> for printing, <b>PNG/JPG</b> to send digitally.</div></div>
 </div></div>
<div class="pg"><div class="frame"></div>
 <div style="position:absolute;left:110px;right:110px;top:100px">
  <h2>Printing tips</h2>
  <div class="txt">• Print on <b>cardstock</b> (250–350 gsm / 80–110 lb) for a premium feel.<br>
  • At home: choose <b>Actual size / 100%</b> and the highest print quality.<br>
  • At a print shop or online printer: upload the <b>PDF Print</b> file and ask for 5x7" cards.<br>
  • Printing double-sided? Make sure both pages are set to <b>flip on the long edge</b>.</div>
  <h2 style="margin-top:36px">Sending digitally</h2>
  <div class="txt">Download as <b>PNG</b> and share on WhatsApp, Messenger, email or Instagram.</div>
  <h2 style="margin-top:36px">Terms of use</h2>
  <div class="txt">This template is for <b>personal use only</b>. You may print and share your own personalised cards.
  You may not resell, share or distribute the template link or the editable files. Sample photos are for display only.</div>
  <h2 style="margin-top:36px">Need help?</h2>
  <div class="txt">Send me a message on Etsy. I'm happy to help!<br>If you love your card, a review means the world to a small shop. ♥</div>
 </div>
 <div class="script" style="position:absolute;left:0;right:0;bottom:100px;text-align:center;font-size:46px">Merry Christmas!</div>
</div></body></html>"""
    open(os.path.join(HERE, "work", f"delivery_{n}.html"), "w").write(html)
print("ok")
