import funktionen_erstellen as fe
import raeume as ra
import pygame as py
import dialoge as dl
import random as rnd


py.init()
py.mixer.init()


hoehe_spiel=1500 
breite_spiel=1000 
#wieso wird die hoehe verstellt wenn breite geaendert wird und vice versa?????????? zumindest beim titelscreen

TITEL_SPIEL ="Deadlock Dungeon"#FUER DICH ELIAS. Wie du willst


screen = py.display.set_mode((hoehe_spiel,breite_spiel))
py.display.set_caption(TITEL_SPIEL)
clock = py.time.Clock()

hauptcharakter_leben = fe.charakter1_Elias.leben #leben der charakter einfuehren zu den objeketeigenschaften | hier auch den hauptcharakter input einfuegen
hauptgegner_endboss = fe.boesewicht
hauptgegner_stage1 = fe.stage1_boesewicht
narrator_stampfl= fe.narrator_stampfl


gegner_debian= fe.gegner_klein1_debian
gegner_arch= fe.gegner_klein2_arch
gegner_redhat= fe.gegner_klein3_redhat
stage1_boss=fe.stage1_boesewicht

pannosch_leben = fe.boesewicht.leben
stage1_boss_leben=fe.stage1_boesewicht.leben
gegner_leben_debian=fe.gegner_klein1_debian.leben
gegner_leben_arch=fe.gegner_klein2_arch.leben
gegner_leben_redhat=fe.gegner_klein3_redhat.leben

schaden_hauptcharakter= 7 #wird erhoeht nach jeder stage
schaden_gegner_alle= 4 #jeder gegner soll und wird einheitlich viel schaden machen von grund auf, individuell angepasst auf gegner "wichtigkeit" in der hauptschleife
SCHADEN_NICHT_VERAENDERN= 4 #schaden der nciht veraendert wirdd
cooldown_angriffe = 2000 #bitte immer in ms angeben elias, wie lange wir wollen, dass ein charakter warten muss bsi eer angreifen kann. 3 sek in dem falle
letzter_angriff = 0 #zwischenspeichern wegen py tick()

verteidigen_aktiv= False
schaden_verteidigen=0



dialog_aktiv_pannosch= False
dialog_aktiv_stampfl= False
geschwindigkeit_gegner= 1.5


#Map fuer Stage 1 wird gewaehlt
bild_pfad, start_x, start_y = ra.stage_1[0] 
stage1 = ra.Raum(bild_pfad, 0, 0)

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
    bild = py.image.load(f"Assets_Elias/Portal/portal_{i:02d}.png").convert_alpha()
    portal.append(py.transform.scale(bild, (168, 168))) #eineinhalbmal so gross wie das original (112), damit es auf der map nicht so klein wirkt

portal_x, portal_y = 3804, 1950 #linke obere ecke, 30 pixel weiter oben als die mitte der ringe auf dem boden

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
auswahl_sound.set_volume(0.1)

ingame_musik = py.mixer.Sound("Assets_Elias/Sound/ingame_musik.ogg")
ingame_musik.set_volume(0.2)

gameover_musik = py.mixer.Sound("Assets_Elias/Sound/game_over_musik.ogg")
gameover_musik.set_volume(0.2)


zustand = "titel" #titel -> auswahl -> spiel
titelmusik.play(-1) #fade in der Titelmusik

spiel_running = True
while spiel_running:

    for aktion in py.event.get():
        if aktion.type == py.QUIT:
            spiel_running = False
            
        if zustand == "titel" and aktion.type == py.KEYDOWN:
            titelmusik.fadeout(1400)
            charakterauswahl_musik.play(-1, fade_ms=1400)
            zustand = "auswahl"

        if zustand == "auswahl" and aktion.type == py.KEYDOWN and aktion.key == py.K_ESCAPE:
            charakterauswahl_musik.fadeout(1400)
            titelmusik.play(-1, fade_ms=1400)
            zustand = "titel"

        if zustand == "gameover" and aktion.type == py.KEYDOWN:
            gameover_musik.fadeout(400)
            titelmusik.play(-1, fade_ms=400)
            hauptcharakter_leben = fe.charakter1_Elias.leben
            spielbarer_charakter.main_charakter_position_x = start_x
            spielbarer_charakter.main_charakter_position_y = start_y
            zustand = "titel"
           

    
    dt=clock.tick(60)/1000 #zeit seit dem letzten frame in sekunden, geschwindigkeit aendert man bei speed in bewegen()

    #Titelbild
    if zustand == "titel":
        nummer = py.time.get_ticks() // 75 % 96 #alle 75 ms das naechste Bild
        screen.blit(titelbilder[nummer], (0, 0))
        py.display.flip()
        continue

    #Charakterauswahl
    if zustand == "auswahl":
        screen.blit(klassenzimmer, (0, 0))

        fx = hoehe_spiel / 1280
        fy = breite_spiel / 720

        for figur, platz in zip(sitzende_figuren, sitzpositionen):
            rect = py.Rect(platz[0] * fx, platz[1] * fy, 64 * fx, 64 * fy)

            if rect.collidepoint(py.mouse.get_pos()):
                rahmen = rect.inflate(16, 16) #gleichmaessiges Skalieren in alle Richtungen
                py.draw.rect(screen, (255, 210, 90), rahmen, 3, border_radius=12) #Gold, 3 Pixel dick, abgerundete Ecken
                fe.textausgabe(screen, str(figur),fe.hintergrund_texte)

                if py.mouse.get_pressed()[0]:
                    spielbarer_charakter = figur
                    hauptcharakter_leben = figur.leben
                    spielbarer_charakter.main_charakter_position_x = start_x
                    spielbarer_charakter.main_charakter_position_y = start_y
                    auswahl_sound.play()
                    charakterauswahl_musik.fadeout(1000)
                    ingame_musik.play(-1, fade_ms=1000)
                    zustand = "spiel"

        py.display.flip()
        continue

    if zustand == "gameover":
        nummer = py.time.get_ticks() // 75 % 96
        screen.blit(game_over[nummer], (0, 0))
        py.display.flip()
        continue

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
    if hauptcharakter_leben>=1:
        spielbarer_charakter.zeichnen(screen, stage1.kamera_x,stage1.kamera_y)

    if pannosch_leben>0:
        hauptgegner_endboss.zeichnen(screen, stage1.kamera_x,stage1.kamera_y)


    if gegner_leben_arch>=1:
        gegner_arch.zeichnen(screen,stage1.kamera_x,stage1.kamera_y)
    if gegner_leben_debian>=1:
        gegner_debian.zeichnen(screen,stage1.kamera_x,stage1.kamera_y)
    if gegner_leben_redhat>=1:
        gegner_redhat.zeichnen(screen,stage1.kamera_x,stage1.kamera_y)

    if stage1_boss_leben>=1:
        stage1_boss.zeichnen(screen,stage1.kamera_x,stage1.kamera_y)

    narrator_stampfl.zeichnen(screen,stage1.kamera_x,stage1.kamera_y)
    
    print(f"x: {spielbarer_charakter.main_charakter_position_x} \ny: {spielbarer_charakter.main_charakter_position_y}")
    
    fe.leben_anzeigen(screen,hauptcharakter_leben)
  
    #print(spielbarer_charakter.rect.colliderect(hauptgegner_endboss.rect)) #lassen wir das drinnen brauche das spaeter noch!!!!! ist terminal ausgeben fuer kollisions abfragen hatte da massive probleme
    if spielbarer_charakter.rect.colliderect(hauptgegner_endboss.rect):
        
        if fe.keys[py.K_r] and dialog_aktiv_pannosch == False:
            dialog_start_pannosch=py.time.get_ticks()
            dialog_aktiv_pannosch=True

        if fe.keys[py.K_r] and dialog_aktiv_pannosch:
            
            zeit_vergangen_panosch=py.time.get_ticks()-dialog_start_pannosch

            if dialog_aktiv_pannosch and zeit_vergangen_panosch<=3000:
                
                fe.textausgabe(screen,f"Panosch: \n{dl.dialoge["Pannosch"][0]}",fe.hintergrund_texte)
            
            elif dialog_aktiv_pannosch and zeit_vergangen_panosch>3000 and zeit_vergangen_panosch<=6000:
                fe.textausgabe(screen,f"Panosch: \n{dl.dialoge["Pannosch"][1]}",fe.hintergrund_texte)

            
            elif dialog_aktiv_pannosch and zeit_vergangen_panosch>=6001 and zeit_vergangen_panosch<=9000:

                fe.textausgabe(screen,f"Panosch: \n{dl.dialoge["Pannosch"][2]}",fe.hintergrund_texte)

                if dialog_aktiv_pannosch and zeit_vergangen_panosch <=9000 and zeit_vergangen_panosch>=8900:
                    pannosch_leben=0
        else:
            dialog_aktiv_pannosch = False

    if spielbarer_charakter.rect.colliderect(narrator_stampfl.rect):
        if fe.keys[py.K_r]and dialog_aktiv_stampfl == False:
                dialog_start_stampfl= py.time.get_ticks()
                dialog_aktiv_stampfl= True
            
        if fe.keys[py.K_r] and dialog_aktiv_stampfl:
            zeit_vergangen_stampfl = py.time.get_ticks()-dialog_start_stampfl
            
            if dialog_aktiv_stampfl and zeit_vergangen_stampfl<=3000:
                fe.textausgabe(screen,f"Stampfl:\n{dl.dialoge["Stampfl"][0]}",fe.hintergrund_texte)
                
            elif dialog_aktiv_stampfl and zeit_vergangen_stampfl > 3000 and zeit_vergangen_stampfl <=6000:
                fe.textausgabe(screen,f"Stampfl: \n {dl.dialoge["Stampfl"][1]}", fe.hintergrund_texte)
            
            elif dialog_aktiv_stampfl and zeit_vergangen_stampfl >6000 and zeit_vergangen_stampfl <=9000:
                fe.textausgabe(screen,f"Stampfl: \n {dl.dialoge["Stampfl"][2]}", fe.hintergrund_texte)
            
            elif dialog_aktiv_stampfl and zeit_vergangen_stampfl >9000 and zeit_vergangen_stampfl <=12000:
                fe.textausgabe(screen,f"Stampfl: \n {dl.dialoge["Stampfl"][3]}", fe.hintergrund_texte)   
                         
    else:
        dialog_aktiv_stampfl = False
            
            
            
            
    if pannosch_leben == 0:
        fe.bewegen_gegner(stage1_boss,spielbarer_charakter,geschwindigkeit_gegner,"ja")

    if stage1_boss_leben <= 0:
        nummer = py.time.get_ticks() // 75 % 24
        screen.blit(portal[nummer], (portal_x - stage1.kamera_x, portal_y - stage1.kamera_y))
        py.display.flip()



    #redhat//  fuehrt vielleciht spaeter zu PROBLEMEN, falls der charakter stirbt dann auf if aendern
    fe.bewegen_gegner(gegner_redhat,spielbarer_charakter,geschwindigkeit_gegner,"nein")
    #arch
    fe.bewegen_gegner(gegner_arch,spielbarer_charakter,geschwindigkeit_gegner,"nein")
    #debian
    fe.bewegen_gegner(gegner_debian,spielbarer_charakter,geschwindigkeit_gegner,"nein")

    bildschirm_x = spielbarer_charakter.main_charakter_position_x - stage1.kamera_x
    bildschirm_y = spielbarer_charakter.main_charakter_position_y - stage1.kamera_y

    
    for angriffe in py.event.get():

        if angriffe.type == py.QUIT:
            spiel_running = False

        if not fe.keys[py.K_q]:
            gegner_leben_arch= fe.angreifen_hauptcharakter(screen,spielbarer_charakter,schaden_hauptcharakter,gegner_leben_arch,
                    (spielbarer_charakter.main_charakter_position_x-gegner_arch.main_charakter_position_x),
                    (spielbarer_charakter.main_charakter_position_y-gegner_arch.main_charakter_position_y),angriffe,bildschirm_x,bildschirm_y)
                
        if not fe.keys[py.K_q]:            
            gegner_leben_redhat= fe.angreifen_hauptcharakter(screen,spielbarer_charakter,schaden_hauptcharakter,gegner_leben_redhat,
                (spielbarer_charakter.main_charakter_position_x-gegner_redhat.main_charakter_position_x),
                (spielbarer_charakter.main_charakter_position_y-gegner_redhat.main_charakter_position_y),angriffe,bildschirm_x,bildschirm_y)
            
        if not fe.keys[py.K_q]:    
            gegner_leben_debian= fe.angreifen_hauptcharakter(screen,spielbarer_charakter,schaden_hauptcharakter,gegner_leben_debian,
                (spielbarer_charakter.main_charakter_position_x-gegner_debian.main_charakter_position_x),
                (spielbarer_charakter.main_charakter_position_y-gegner_debian.main_charakter_position_y),angriffe,bildschirm_x,bildschirm_y)
            
        if not fe.keys[py.K_q]:
            stage1_boss_leben= fe.angreifen_hauptcharakter(screen,spielbarer_charakter,schaden_hauptcharakter,stage1_boss_leben,
                (spielbarer_charakter.main_charakter_position_x-stage1_boss.main_charakter_position_x),
                (spielbarer_charakter.main_charakter_position_y-stage1_boss.main_charakter_position_y),angriffe,bildschirm_x,bildschirm_y)

   

    if gegner_leben_arch>0:
        hauptcharakter_leben,letzter_angriff=fe.angreifen_gegner(schaden_gegner_alle,hauptcharakter_leben,
                (spielbarer_charakter.main_charakter_position_x-gegner_arch.main_charakter_position_x),
                (spielbarer_charakter.main_charakter_position_y-gegner_arch.main_charakter_position_y),"nein",cooldown_angriffe,"nein",letzter_angriff)
    if gegner_leben_debian>0:    
        hauptcharakter_leben,letzter_angriff=fe.angreifen_gegner(schaden_gegner_alle,hauptcharakter_leben,
                (spielbarer_charakter.main_charakter_position_x-gegner_debian.main_charakter_position_x),
                (spielbarer_charakter.main_charakter_position_y-gegner_debian.main_charakter_position_y),"nein",cooldown_angriffe,"nein",letzter_angriff)
    if gegner_leben_redhat>0:
        hauptcharakter_leben, letzter_angriff=fe.angreifen_gegner(schaden_gegner_alle,hauptcharakter_leben,
                (spielbarer_charakter.main_charakter_position_x-gegner_redhat.main_charakter_position_x),
                (spielbarer_charakter.main_charakter_position_y-gegner_redhat.main_charakter_position_y),"nein",cooldown_angriffe,"nein",letzter_angriff)
    if stage1_boss_leben>0:
        hauptcharakter_leben,letzter_angriff=fe.angreifen_gegner(schaden_gegner_alle,hauptcharakter_leben,
                (spielbarer_charakter.main_charakter_position_x-stage1_boss.main_charakter_position_x),
                (spielbarer_charakter.main_charakter_position_y-stage1_boss.main_charakter_position_y),"ja",cooldown_angriffe,"ja",letzter_angriff)
        #das mit tupel unpacking hier ist boese, 2 werte werden retourniert!

    schaden_gegner_alle,verteidigen_aktiv=fe.verteidigen(screen,bildschirm_x,bildschirm_y,verteidigen_aktiv,schaden_gegner_alle,SCHADEN_NICHT_VERAENDERN)
    

    if hauptcharakter_leben <=0:
        zustand = "gameover"
        py.mixer.stop() #alle laufenden Sounds werden gestoppt
        gameover_musik.play()
        continue

 

    
    py.display.flip()
