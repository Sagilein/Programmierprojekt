import funktionen_erstellen as fe
import räume as ra
import pygame as py

py.init()


Hoehe_spiel=998 #veraendern bei bedarf 
Breite_spiel=576 #veraendern bei bedarf 

TITEL_SPIEL ="Deadlock Dungeon"#FUER DICH ELIAS. Wie du willst

spielbarer_charakter = fe.charakter4_Popohannes#fe.Hauptcharaktere wird aus der objektemenge genommen. als input!. weiß nciht wie wir  das machen wollen | das muessen wir mit cursor inputmachen. keine ahnung wie 



screen = py.display.set_mode((Hoehe_spiel,Breite_spiel))
py.display.set_caption(TITEL_SPIEL)
clock = py.time.Clock()

hauptcharakter_leben = fe.charakter4_Popohannes.leben #leben der charakter einführen zu den objeketeigenschaften | hier auch den hauptcharakter input einfuegen

spawn_raum = ra.Raum('Assets_Elias/Räume/welt_stage1.png', 0, 1300)


spiel_running = True
while spiel_running:

    for aktion in py.event.get():
        if aktion.type == py.QUIT:
            spiel_running = False

    dt=clock.tick(60)/500 #geschwindigkeit aendern, 500 als beispiel siehste was ich meine wenn du es veraenderst
    maus_pos = py.mouse.get_pos() #abfragen wo mauscursor ist


    spielbarer_charakter.bewegen(dt) #zum bewegen spater

    #Kamera: linke obere Ecke des Fensters in der Welt, so berechnet, dass die Figur immer in der Fenstermitte steht (+32 = halbe Figur)
    spawn_raum.kamera_x = spielbarer_charakter.main_charakter_position_x + 32 - Hoehe_spiel // 2
    spawn_raum.kamera_y = spielbarer_charakter.main_charakter_position_y + 32 - Breite_spiel // 2

    spawn_raum.zeichnen(screen) #heir musst du glaub ich deine overworld einfügen keien ahnugn wie, wir können eine variable mit einer png datei vesehen à la Klassenraum und das ist der grüne hintergrund wenn du verstehst, 

    #Gibt der Figur die Kamera, damit sie weiß, wo im Fenster sie gezeichnet wird
    spielbarer_charakter.zeichnen(screen, spawn_raum.kamera_x, spawn_raum.kamera_y)

    fe.leben_anzeigen(screen,hauptcharakter_leben)


    if spielbarer_charakter.rect.collidepoint(maus_pos):
        ausgabe_charakter_hover = f"{spielbarer_charakter}"
        fe.textausgabe(screen,ausgabe_charakter_hover)

    

    
    py.display.flip()
