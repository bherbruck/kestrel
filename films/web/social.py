from preview import *
html="""<!doctype html><html lang="en"><meta charset="utf-8">
<link rel="stylesheet" href="site/style.css">
<style>
body{overflow:hidden;margin:0;background:#060b0e url('site/assets/front.webp') 50% 55%/cover no-repeat;width:100vw;height:100vh;position:relative}
body:before{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#03080de8,#0206098c 23%,transparent 52%),linear-gradient(0deg,#040709d9,transparent 28%,transparent 83%,#04080977)}
.brand,.credit,.lead,.spec{position:absolute;left:5.2vw}
.brand{top:8%;font-size:1.32vw;letter-spacing:.17em}
.brand img{width:3.7vw;height:auto;margin-right:1.1vw}
.credit{bottom:7.7%;font-size:1.65vw;letter-spacing:-.01em}
.credit img{width:3.1vw;height:auto}
.lead{top:31%}
.label{font-size:1.15vw;letter-spacing:.13em}
h1{margin:2vw 0 1.6vw;width:42vw}
p{font-size:2.3vw;font-weight:410;letter-spacing:-.045em;color:#eef3f9}
.spec{bottom:9%;right:5.2vw;left:auto;color:#d6dfe8;font:1.06vw Plex;letter-spacing:.11em}
.spec b{color:#dbff38;padding:0 12px}
</style>
<div class="brand"><img src="site/assets/wing.svg">Tangency <b>Motors</b></div>
<div class="lead"><div class="label"><i></i>Electric fastback concept</div><h1><img src="site/assets/kestrel.svg"></h1><p>Dual motor. All-wheel drive.</p></div>
<div class="credit"><img src="site/assets/solidcraft.svg"><span>made with <strong>solidcraft</strong></span></div>
<div class="spec">2,242 SOLID BODIES<b>/</b>136 JOINTS</div></html>"""
Path('share.html').write_text(html)
with sync_playwright() as pw:
 b=browser(pw)
 for k,w,h in [('og',1200,630),('github',1280,640)]:
  p=b.new_page(viewport=dict(width=w,height=h))
  p.goto(Path('share.html').resolve().as_uri())
  p.evaluate('document.fonts.ready')
  p.screenshot(path='site/assets/kestrel_'+k+'.jpg',quality=96)
 b.close()
