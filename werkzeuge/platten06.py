"""Neutrale 3MF, getrennt nach Schnittstelle. Ohne Geräteeinstellungen und G-Code."""
from werkzeuge.druckstart import SRC, OUT, lese, schreibe_3mf, A
from zipfile import ZipFile
from xml.etree import ElementTree as ET

base=SRC/'06'
d=base/'Platten'
def platzieren(name,zeilen,version="06"):
    a=9
    rows=[]
    for row in zeilen:
        teile=[]
        for n in row:
            if not n.startswith(('passproben/','vergleich/')):n=version+'/'+n
            v,f=lese(SRC/(n+'.stl'))
            x,y,z=zip(*v)
            teile.append((n,min(x),min(y),max(x)-min(x),max(y)-min(y)))
        rows.append((teile,sum(q[3] for q in teile)+a*(len(teile)-1), max(q[4] for q in teile)))
    hoehe=sum(r[2] for r in rows)+a*(len(rows)-1)
    assert hoehe<320
    y=(350-hoehe)/2
    obj=[]
    for teile,w,h in rows:
        assert w<320
        x=(350-w)/2
        for n,dx,dy,b,t in teile:
            obj.append((n,round(x-dx,5),round(y-dy+(h-t)/2,5)))
            x+=b+a
        y+=h+a
    pfad=SRC/version/'Platten'/(name+'.3mf')
    schreibe_3mf(pfad,obj)
    with ZipFile(pfad) as z:
        assert z.testzip() is None
        m=ET.fromstring(z.read('3D/3dmodel.model'))
        assert len(m.findall('.//{*}item'))==len(obj)
    print(name,len(obj))
def main():
    d.mkdir(exist_ok=True,parents=True)
    platzieren('00_Zuerst',[[n for n,_,_ in A[:3]]+['0_Abgleich/Einsatz'],
                             ['0_Abgleich/'+t for t in ['NEMA17_31','T8_LK16','Luefter_32','Luefter_33']]])
    for r in ['26','27']:
        platzieren('01_Front_'+r,[['Z/Vorne_rechts_'+r,'Z/Motor_42x34','Z/Abstand_15']])
        platzieren('01_Front_lang_'+r,[['Z/Vorne_lang_'+r,'Z/Motor_42x34','Z/Abstand_15']])
        platzieren('02_Seiten_'+r,[['Z/Links_'+r,'Z/Rechts_'+r],['Z/Abstand_15','Z/Motor_42x34','Z/Motor_42x34','Z/Abstand_15']])
        platzieren('03_Wagen_'+r,[['Kopf/Wagen_'+r,'Kopf/Eddy_'+r,'Kopf/Steg','Kopf/Steg'],['Kopf/Schutzgitter','Kopf/Frontkanal']])
    for c in ['25-5','26']:
        platzieren('04_Traeger_C'+c,[['Kopf/Traeger_B15_C'+c]])
    for p in ['32','33']:
        for t in ['10','15']:
            platzieren('05_Luft_R'+p+'_T'+t,[['Kopf/Seite_L_'+p,'Kopf/Kanal_L_'+t,'Kopf/Kanal_R_'+t,'Kopf/Seite_R_'+p]])
if __name__=='__main__':main()
