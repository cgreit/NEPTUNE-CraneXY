"""Draufsicht mit zum Lesen vergrößerten Rollen. SVG für die Werkbank."""
from pathlib import Path
from html import escape
d=Path(__file__).resolve().parents[1]/'druck/07'
ink='#162f42'
teal='#087965'
silber='#e0e9ed'
muted='#465f70'
orange='#ce530b'
blau='#0074b2'
doc=['<svg xmlns="http://www.w3.org/2000/svg" width="1460" height="1170" viewBox="0 0 1460 1170" font-family="DejaVu Sans, sans-serif">','<title>CraneXY 07 • offene CoreXY-Riemen, links A und rechts B</title>']
a=doc.append
def text(x,y,t,z=17,c=ink,b=400,anchor='start'):
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{z}" fill="{c}" font-weight="{b}">{escape(t)}</text>')
def rect(x,y,w,h,c,r=0):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
def circ(x,y,r,c,stroke='none',sw=1):
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(t,c,w=2):
    a(f'<path d="{t}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
rect(0,0,1460,1170,'#eef3f6')
rect(0,0,1460,104,ink)
text(38,42,'NEPTUNE   /   CRANEXY     +     07',18,'#8de1c7',700)
text(38,82,'Riemenführung von oben',33,'white',700)
text(1418,44,'LED hinten   •   Hoher Bügel vorn',20,'white',600,'end')
text(1418,78,'Montagefolge 1 bis 5   /   Rollen und Abstände vergrößert',17,'#c7dee5',400,'end')
for j,(letter,c,info) in enumerate([('A',orange,'UNTEN   /   MOTOR RECHTS'),('B',blau,'OBEN   /   MOTOR LINKS')]):
    x=34+j*708
    a(f'<g transform="translate({x} 125)">')
    rect(0,0,684,647,'white',18)
    rect(20,19,50,48,c,10)
    text(45,53,letter,31,'white',700,'middle')
    text(86,50,info,23,ink,700)
    text(657,49,'Z '+str(768+22*j),20,c,700,'end')
    rect(108,150,468,376,'#ecf2f4',11)
    rect(141,178,402,320,'white',5)
    rect(141,150,402,6,'#f1cb69',2)
    rect(94,291,496,25,'#cedee6',4)
    rect(302,288,80,89,ink,11)
    text(342,343,'KOPF',19,'white',700,'middle')
    text(342,133,'LED',15,muted,700,'middle')
    text(342,553,'VORN',15,muted,700,'middle')
    a('<g transform="translate(684 0) scale(-1 1)">' if j else '<g>')
    rect(587,493,58,58,'#c4d2da',9)
    rect(277,313,30,22,ink,4)
    rect(377,313,30,22,ink,4)
    for k,(u,v) in enumerate([(68,308),(68,119),(616,119),(616,522),(584,340)]):
        circ(u,v,13,'#c4d4df' if k==4 else '#ffe3b4',ink,2)
        circ(u,v,4,'white',ink,1.3)
    path('M 277 324 H 68 A 16 16 0 0 1 52 308 V 119 A 16 16 0 0 1 68 103 H 616 A 16 16 0 0 1 632 119 V 522 A 16 16 0 0 1 600 522 V 340 A 16 16 0 0 0 584 324 H 407',c,5.5)
    for u,v,rot in [(190,324,180),(52,197,-90),(308,103,0),(632,254,90),(600,435,-90),(470,324,180)]:
        a(f'<path transform="translate({u} {v}) rotate({rot})" d="M-11 -8 L7 0 L-11 8 Z" fill="{c}"/>')
    a('</g>')
    for i,(u,v,lab) in enumerate([(93,271,'20T'),(119,134,'20T'),(565,134,'20T'),(517,479,'Motor'),(541,385,'glatt')]):
        if j:u=684-u
        circ(u,v,15,c)
        text(u,v+6,str(i+1),17,'white',700,'middle')
        text(u+(23 if u<342 else -23),v+6,lab,17,ink,600,'start' if u<342 else 'end')
    text(342,595,'Start rechts   →   Ende links' if j else 'Start links   →   Ende rechts',21,c,700,'middle')
    text(342,626,'Zähne an beiden Klemmen nach hinten zur LED',17,muted,400,'middle')
    a('</g>')
rect(34,792,1392,344,'white',18)
text(62,836,'Rollen und Distanzhülsen',24,ink,700)
text(1394,836,'Je Achse von der Grundplatte zum Deckel   /   alle Maße in mm',17,muted,400,'end')
for k,(name,teile) in enumerate([('Heck links + rechts',[(5.5,'5,5'),(13,'20T'),(9,'9'),(13,'20T'),(5.5,'5,5')]),('Arm links außen  ·  rechts innen',[(5.5,'5,5'),(13,'A'),(27.5,'27,5')]),('Arm rechts außen  ·  links innen',[(27.5,'27,5'),(13,'B'),(5.5,'5,5')])]):
    y=870+k*67
    text(63,y+28,name,18,ink,600)
    x=410
    for v,l in teile:
        color=(orange if x<670 else blau) if v==13 else silber
        rect(x,y,v*14-4,44,color,6)
        text(x+v*7-2,y+29,l,18,'white' if v==13 else ink,700,'middle')
        x+=v*14
    text(1080,y+28,['Beide Rollen verzahnt','Links 20T, rechts glatt','Rechts 20T, links glatt'][k],18,ink,500)
text(62,1102,'46 mm lichte Höhe. BZ 3D je 13 mm. Nur die Lagerinnenringe abstützen. Die Riemen bleiben auf ihrer Ebene.',18,teal,600)
a('</svg>')
(d/'Riemenplan.svg').write_text('\n'.join(doc))
