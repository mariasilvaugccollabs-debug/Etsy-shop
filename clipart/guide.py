"""Thank-you + terms of use PDF for the Valentine clip art pack."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
E = os.environ.get
FIN = E("FINAL", "final")
F = os.path.join(HERE, FIN, E("PACKNAME", "Valentine_Watercolor_Clipart"))
TITLE = E("TITLE", "Watercolor Valentine")
NI, NW, NF, NP = (int(x) for x in E("COUNTS", "80,25,25,21").split(","))
SI, SW, SF = E("SIZES", "~2100 px|3000 px wide|~2200 px").split("|")
IM1, IM2, IM3 = E("IMGS", "03_Heart_Polka_Dot.png|18_Cherries_Bow.png|05_Heart_Checkered.png").split("|")
NZ = E("NZIP", "5")
def img(folder, name, w, style=""):
    from PIL import Image
    t = os.path.join(HERE, FIN, "thumb_" + name)
    im = Image.open(f"{F}/{folder}/{name}").convert("RGBA"); im.thumbnail((w * 3, w * 3)); im.save(t)
    return f'<img src="file://{t}" style="width:{w}px;position:absolute;{style}">'
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Cormorant+Garamond:ital,wght@1,500&family=Montserrat:wght@500;600;700&display=block" rel="stylesheet">'
CSS = """*{box-sizing:border-box;margin:0;padding:0}body{font-family:Montserrat,sans-serif;color:#5A2A33}
.pg{width:816px;height:1056px;position:relative;overflow:hidden;background:#FFF6F3;page-break-after:always}
.frame{position:absolute;inset:28px;border:2px solid #F07FA0;border-radius:22px}
.script{font-family:'Dancing Script',cursive;color:#C8102E;font-weight:700;line-height:1.05}
.serif{font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:500}
.caps{font-weight:600;letter-spacing:.16em;text-transform:uppercase}
h2{font-family:'Dancing Script',cursive;color:#C8102E;font-size:36px;margin:0 0 12px}
.box{position:absolute;left:90px;right:90px}.txt{font-size:14.5px;line-height:1.6}
ul{padding-left:20px}li{margin:4px 0}
.cols{display:flex;gap:40px}.cols>div{flex:1}
.n{display:inline-block;min-width:44px;font-weight:700;color:#C8102E}"""
p1 = f"""<div class="pg"><div class="frame"></div>
{img('01_Illustrations',IM1,120,'left:62px;top:60px;transform:rotate(-12deg)')}
{img('01_Illustrations',IM2,130,'right:46px;top:40px;width:104px;transform:rotate(10deg)')}
<div class="box" style="top:120px;text-align:center">
 <div class="caps" style="font-size:13px;color:#F07FA0">Thank you for your purchase</div>
 <div class="script" style="font-size:66px;margin-top:10px">{TITLE}</div>
 <div class="serif" style="font-size:24px;margin-top:4px">Clip Art Collection · {NI+NW+NF+NP} files</div></div>
<div class="box txt" style="top:330px">
 <h2>What's inside</h2>
 <div><span class="n">{NI}</span>Illustrations (transparent PNG, {SI})</div>
 <div><span class="n">{NW}</span>Word art phrases (transparent PNG, {SW})</div>
 <div><span class="n">{NF}</span>Frames, labels, banners &amp; borders (transparent PNG, {SF})</div>
 <div><span class="n">{NP}</span>Seamless digital papers (JPG, 12x12 in, 3600 x 3600 px)</div>
 <div style="margin-top:8px">All files are 300 DPI. The collection comes in {NZ} ZIP files; download all {NZ} and unzip them on a computer.</div>
 <h2 style="margin-top:30px">How to use</h2>
 <ul><li>Drag the PNGs into Canva, Procreate, Photoshop, Cricut Design Space, Silhouette, Word, Google Slides and similar apps.</li>
 <li>The background is transparent, so you can layer elements on top of photos, papers and each other.</li>
 <li>Digital papers repeat seamlessly: tile them side by side for bigger backgrounds, wrapping paper or fabric mock-ups.</li>
 <li>On a phone, unzip with the Files app (iPhone) or Files by Google (Android) before importing.</li></ul></div>
{img('01_Illustrations',IM3,110,'left:80px;bottom:70px;transform:rotate(8deg)')}
<div class="script" style="position:absolute;left:0;right:0;bottom:84px;text-align:center;font-size:40px">Happy creating!</div>
</div>"""
p2 = """<div class="pg"><div class="frame"></div>
<div class="box" style="top:90px;text-align:center"><div class="script" style="font-size:56px">Terms of Use</div></div>
<div class="box txt" style="top:200px"><div class="cols">
<div><h2>You can</h2><ul>
<li>Use the files for personal projects: cards, invitations, party decor, scrapbooking, journaling.</li>
<li>Use them in commercial products you sell: printed items, stickers, mugs, t-shirts, cards, invitations, social media posts and marketing.</li>
<li>Use them in finished digital products such as printable cards or invitations, as long as the clip art is part of a new design and not offered on its own.</li>
<li>Resize, recolour and combine the elements with your own work.</li></ul></div>
<div><h2>Please don't</h2><ul>
<li>Resell, share or give away the files themselves, alone or in a bundle, edited or unedited.</li>
<li>Sell them as clip art, digital stickers, sublimation PNGs, papers, brushes, stamps or Canva elements.</li>
<li>Upload them to print-on-demand libraries, template marketplaces or free resource sites as separate elements.</li>
<li>Use them in logos or trademarks, or claim the original artwork as your own.</li></ul></div></div>
<h2 style="margin-top:30px">Good to know</h2><ul>
<li>No credit is needed, but a shout-out is always appreciated.</li>
<li>Colours can look slightly different on screen and in print.</li>
<li>This is a digital download: no physical item will be shipped.</li>
<li>Questions or a problem with a file? Send a message through Etsy and we'll help you.</li></ul></div>
<div class="script" style="position:absolute;left:0;right:0;bottom:90px;text-align:center;font-size:34px">With love, MaridigitalshopCo</div>
</div>"""
os.makedirs(os.path.join(HERE, FIN), exist_ok=True)
open(os.path.join(HERE, FIN, "guide.html"), "w").write(f"<!DOCTYPE html><html><head><meta charset='utf-8'>{FONTS}<style>{CSS}</style></head><body>{p1}{p2}</body></html>")
