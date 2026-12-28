"""Kalte Montage. 3MF ohne Profildaten. Nur eine der beiden Rahmenweiten verwenden."""
from werkzeuge.platten06 import SRC,platzieren
from werkzeuge.druckstart import lese

def main():
    out=SRC/'07'
    (out/'Platten').mkdir(exist_ok=True)
    for f in out.rglob('*.stl'):lese(f)
    def druck(name,*zeilen):
        platzieren(name,[z.split() for z in zeilen],'07')
    druck('Optional_Ausrichtung','Bruecke/Lehre_15_10 Bruecke/Lehre_15_10')
    druck('00_Saettel_26','Bruecke/Sattel_L_26 Bruecke/Sattel_R_26')
    druck('01_Klemmen','Klemmen/Traeger_L Klemmen/Backe_L Klemmen/Backe_R Klemmen/Traeger_R')
    druck('02_X_Arme','Bruecke/Arm_L Bruecke/Arm_R',
          'Bruecke/Deckel_L Antrieb/Turm Antrieb/Turm Bruecke/Deckel_R')
    druck('03_Heck','Antrieb/Heck_L Antrieb/Heck_R',
          'Antrieb/Heckdeckel_L Antrieb/Turm Antrieb/Turm Antrieb/Heckdeckel_R')
    for b in ('443','444'):
        druck('04_Motoren_'+b,'Antrieb/Motor_B_L_'+b+' Antrieb/Motor_A_R_'+b,
              ('Antrieb/Heckdistanz_'+b+' Antrieb/Pfosten_'+b+' ')*2)
if __name__=='__main__':main()
