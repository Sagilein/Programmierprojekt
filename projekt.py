import funktionen_erstellen as fe
import raeume as ra
import pygame as py
import dialoge as dl
import random as rnd


py.init()
py.mixer.init()


hoehe_spiel=1500 #veraendern bei bedarf fuer fenster thomas 1500, elias : 998
breite_spiel=1000 #veraendern bei bedarf fuer fenster thomas 1000, thomas: 576

TITEL_SPIEL ="Deadlock Dungeon"#FUER DICH ELIAS. Wie du willst

spielbarer_charakter = fe.charakter1_Elias#fe.Hauptcharaktere wird aus der objektemenge genommen. als input!. weiss nciht wie wir  das machen wollen | das muessen wir mit cursor inputmachen. keine ahnung wie 



screen = py.display.set_mode((hoehe_spiel,breite_spiel))
py.display.set_caption(TITEL_SPIEL)
clock = py.time.Clock()

hauptcharakter_leben = fe.charakter1_Elias.leben #leben der charakter einfuehren zu den objeketeigenschaften | hier auch den hauptcharakter input einfuegen
hauptgegner_endboss = fe.boesewicht


gegner_debian= fe.gegner_klein1_debian
gegner_arch= fe.gegner_klein2_arch
gegner_redhat= fe.gegner_klein3_redhat

#Map fuer Stage 1 wird gewaehlt
bild_pfad, start_x, start_y = ra.stage_1[0] 
stage1 = ra.Raum(bild_pfad, 0, 0)


spielbarer_charakter.main_charakter_position_x = start_x #figur in den anfangsraum dieser welt setzen
spielbarer_charakter.main_charakter_position_y = start_y


dialog_aktiv= False
dialog_zeit= 3000#in ms
dialog_start =0

geschwindigkeit_gegner= 1.5

#Titelbild: 96 Durchlaeufe fuer alle 96 Einzelbilder, damit wir den Titelscreen fluessig animiert haben
titelbilder = []
for i in range(96):
    bild = py.image.load(f"Assets_Elias/Titelbild/titel_{i:02d}.png").convert()
    titelbilder.append(py.transform.scale(bild, (hoehe_spiel, breite_spiel)))

#Personen im Klassenzimmer (Charakterauswahl)
sitzende_figuren = [
    fe.charakter4_Popohannes, fe.charakter2_Thomas, fe.charakter1_Elias, fe.charakter3_Oemer,
    fe.charakter10_Fatmaguel, fe.charakter8_Juliana, fe.charakter9_Vanessa,
    fe.charakter6_Anes, fe.charakter5_David, fe.charakter7_Serhat
    ]

sitzpositionen = [
    (224, 272), (416, 272), (608, 272), (800, 272),
    (320, 416), (512, 416), (704, 416),
    (224, 560), (512, 560), (800, 560)
]

#Gegenstaende im Klassenzimmer, durch die man nicht durchgehen kann
sperren = [py.Rect(139,132,138,66),
           py.Rect(952,195,290,95),
           py.Rect(184,243,720,89),
           py.Rect(184,387,720,89),
           py.Rect(184,531,720,89)]
boden = py.Rect(40,144,1200,528)
tuer = py.Rect(40,144,99,24)

#Klassenzimmer & Charaktere anzeigen
klassenzimmer = py.image.load('Assets_Elias/Klassenzimmer_Hub/klassenzimmer_hintergrund.png').convert_alpha()
for figur, platz in zip(sitzende_figuren, sitzpositionen):
    sitzbild = py.image.load(figur.bild_pfad.replace(".png","_sitzen.png")).convert_alpha()
    klassenzimmer.blit(sitzbild, platz)

klassenzimmer = py.transform.scale(klassenzimmer, (hoehe_spiel, breite_spiel))

#Portal am Ende jeder Stage, wenn der Stageboss besiegt wurde, um zur naechsten Stage zu kommen
portal = []
for i in range(24):
    portal.append(py.image.load(f"Assets_Elias/Portal/portal_{i:02d}.png").convert_alpha())

#Game Over Screen
game_over = []
for i in range(96):
    bild = py.image.load(f"Assets_Elias/Game_Over/game_over_{i:02d}.png").convert_alpha()
    game_over.append(py.transform.scale(bild, (hoehe_spiel, breite_spiel)))

#Abschnitt fuer saemtliche Musik/Sfx, die eingespielt wird
titelmusik = py.mixer.Sound("Assets_Elias/Sound/titel_musik.ogg")
titelmusik.set_volume(0.2)

charakterauswahl_musik = py.mixer.Sound("Assets_Elias/Sound/auswahl_musik.ogg")
charakterauswahl_musik.set_volume(0.1)

auswahl_sound = py.mixer.Sound("Assets_Elias/Sound/auswahl_ton.ogg")
auswahl_sound.set_volume(0.3)

ingame_musik = py.mixer.Sound("Assets_Elias/Sound/ingame_musik.ogg")
ingame_musik.set_volume(0.2)


zustand = "titel" #titel -> auswahl -> spiel
titelmusik.play(-1) #fade in der Titelmusik

spiel_running = True
while spiel_running:

    for aktion in py.event.get():
        if aktion.type == py.QUIT:
            spiel_running = False
        if zustand == "titel" and aktion.type == py.KEYDOWN: #taste gedrueckt: titelbild ist fertig
            titelmusik.fadeout(1400)
            charakterauswahl_musik.play(-1, fade_ms=1400)
            zustand = "auswahl"
            

    dt=clock.tick(60)/1000 #zeit seit dem letzten frame in sekunden, geschwindigkeit aendert man bei speed in bewegen()

    #Titelbild
    if zustand == "titel":
        nummer = py.time.get_ticks() // 75 % 96 #alle 75 ms das naechste Bild
        screen.blit(titelbilder[nummer], (0, 0))
        py.display.flip()
        continue

    #der """ gekennzeichnete Code ist die Charakterauswahl, hab sie nur auskommentiert, dass du weiterarbeiten kannst!
    """#Charakterauswahl
    if zustand == "auswahl":
        screen.blit(klassenzimmer, (0, 0))
        py.display.flip()
        continue"""

    maus_pos = py.mouse.get_pos() #abfragen wo mauscursor ist

    #Kollision: stehen die Fuesse nach dem gehen in einer wand, geht die Figur zurueck
    alt_x = spielbarer_charakter.main_charakter_position_x
    alt_y = spielbarer_charakter.main_charakter_position_y

    spielbarer_charakter.bewegen(dt)

    x = spielbarer_charakter.main_charakter_position_x
    y = spielbarer_charakter.main_charakter_position_y

    #beide richtungen einzeln pruefen, so kann die figur an der wand entlang rutschen
    if not stage1.fuesse_frei(x, alt_y): #nur der schritt nach links/rechts
        spielbarer_charakter.main_charakter_position_x = alt_x
        x = alt_x

    if not stage1.fuesse_frei(x, y): #nur der schritt nach oben/unten
        spielbarer_charakter.main_charakter_position_y = alt_y

    #Kamera: linke obere Ecke des Fensters in der Welt, so berechnet, dass die Figur immer in der Fenstermitte steht (+32 = halbe Figur)
    stage1.kamera_x = spielbarer_charakter.main_charakter_position_x + 32 - hoehe_spiel // 2
    stage1.kamera_y = spielbarer_charakter.main_charakter_position_y + 32 - breite_spiel // 2

    stage1.zeichnen(screen) #Welt wird geladen

    #Gibt der Figur die Kamera, damit sie weiss, wo im Fenster sie gezeichnet wird
    spielbarer_charakter.zeichnen(screen, stage1.kamera_x,stage1.kamera_y)
    hauptgegner_endboss.zeichnen(screen, stage1.kamera_x,stage1.kamera_y)
   
    gegner_arch.zeichnen(screen,stage1.kamera_x,stage1.kamera_y)
    gegner_debian.zeichnen(screen,stage1.kamera_x,stage1.kamera_y)
    gegner_redhat.zeichnen(screen,stage1.kamera_x,stage1.kamera_y)
    
    print("X:", spielbarer_charakter.main_charakter_position_x,
      "Y:", spielbarer_charakter.main_charakter_position_y)
    fe.leben_anzeigen(screen,hauptcharakter_leben)
  
    #print(spielbarer_charakter.rect.colliderect(hauptgegner_endboss.rect)) #lassen wir das drinnen brauche das spaeter noch!!!!! ist terminal ausgeben fuer kollisions abfragen hatte da massive probleme
    if spielbarer_charakter.rect.colliderect(hauptgegner_endboss.rect):
        
        if fe.keys[py.K_r] and dialog_aktiv == False:
            dialog_start_pannosch=py.time.get_ticks()
            dialog_aktiv=True

        if fe.keys[py.K_r] and dialog_aktiv:
            
            zeit_vergangen_panosch=py.time.get_ticks()-dialog_start_pannosch

            if dialog_aktiv and zeit_vergangen_panosch<=3000:
                
                fe.textausgabe(screen,f"Panosch: \n{dl.dialoge["Pannosch"][0]}")
            
            elif dialog_aktiv and zeit_vergangen_panosch>3000 and zeit_vergangen_panosch<=6000:
                fe.textausgabe(screen,f"Panosch: \n{dl.dialoge["Pannosch"][1]}")
            
            elif dialog_aktiv and zeit_vergangen_panosch>=6001 and zeit_vergangen_panosch<=9000:
                fe.textausgabe(screen,f"Panosch: \n{dl.dialoge["Pannosch"][2]}")
    #redhat
    fe.bewegen_gegner(gegner_redhat,spielbarer_charakter,geschwindigkeit_gegner)
    #arch
    fe.bewegen_gegner(gegner_arch,spielbarer_charakter,geschwindigkeit_gegner)
    #debian
    fe.bewegen_gegner(gegner_debian,spielbarer_charakter,geschwindigkeit_gegner)


    if spielbarer_charakter.rect.collidepoint(maus_pos):
        ausgabe_charakter_hover = f"{spielbarer_charakter}"
        fe.textausgabe(screen,ausgabe_charakter_hover) 

    

    
    py.display.flip()
