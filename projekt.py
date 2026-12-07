import funktionen_erstellen as fe 
import pygame as py 

py.init()


Hoehe_spiel=2000 #veraendern bei bedarf 
Breite_spiel=1000 #veraendern bei bedarf 

TITEL_SPIEL ="Der Würtz"#FUER DICH ELIAS. Wie du willst

spielbarer_charakter = fe.charakter1#fe.Hauptcharaktere wird aus der objektemenge genommen. als input!. weiß nciht wie wir  das machen wollen


screen = py.display.set_mode((Hoehe_spiel,Breite_spiel))
py.display.set_caption(TITEL_SPIEL)
clock = py.time.Clock()

hauptcharakter_leben = fe.charakter1.leben #leben der charakter einführen zu den objeketeigenschaften

spiel_running = True
while spiel_running:

    for aktion in py.event.get():
        if aktion.type == py.QUIT:
            spiel_running = False

    dt=clock.tick(60)/500
    
    spielbarer_charakter.bewegen(dt) #zum bewegen spater

    screen.fill(fe.gruen) #heir musst du glaub ich deine overworld einfügen keien ahnugn wie

    spielbarer_charakter.zeichnen(screen)
    
            

    py.display.flip()
