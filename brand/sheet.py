import doodles as D
o=[D.DEFS,'<rect width="900" height="300" fill="#FBF6EF"/>']
INK="#B3122E";G="#C9A45C"
o.append(D.bow(80,100,1.3,INK,"#F3C9CF"))
o.append(D.ornament(200,120,32,INK,"#F3C9CF",20))
o.append(D.holly(320,110,1.2,"#234A35","#7FA36B","#C8102E"))
o.append(D.present(400,90,90,70,INK,"#9DBF8F","#C8102E"))
o.append(D.candy_cane(540,60,1.2,INK))
o.append(D.mug(620,90,1.1,INK,"#F3C9CF"))
o.append(D.scribble_frame(760,40,110,140,G))
for x,y in [(100,230),(200,240)]: o.append(D.sparkle(x,y,10,G))
o.append(D.asterisk(300,240,9,G)); o.append(D.curl(400,230,14,G)); o.append(D.squiggle(450,240,600,240,G))
open('sheet.html','w').write('<html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="900" height="300">'+"".join(o)+'</svg></body></html>')
