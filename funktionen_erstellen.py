import pygame as py
import random as rnd
#import cv2 as cv, fuer spaeter, falls wir videos einfuehren wollen



#farben 
weiss = (255,255,255)
schwarz= (0,0,0)
gruen = (0,255,0)
rot = (255,0,0)
blau = (0,0,255)
hellbraun = (210,180,140)

#charaktere erstellung mit name, leben als Oberklasse!!!
#unterklassen sind gegner, bosse, hauptcharaktere

class Charaktere: #Oberklasse!

    def __init__(self,name,leben, bild_pfad=None): #das mit der besonderen faehigkeit bauen wir nicht bei 'allen charakteren' sonderlichen aus. is nicht der sinn so zu uebertreiben
        self.name = name
        self.leben = leben
        self.bild_pfad = bild_pfad
        self.bild = None

charakter_bilder = "Assets_Elias/Charaktere/" #Kurzschreibweise fuer den Pfad zum Ordner, damit wir nicht bei jedem Charakter den ganzen Pfad ewig lang stehen haben
boesewichte_bilder = "Assets_Elias/Boesewichte/" #find ich gut ist fuer die boesen

class Hauptcharaktere(Charaktere): #unterklasse hauptcharaktere

    def __init__(self,name,leben,main_charakter_position_y,main_charakter_position_x,spezial_faehigkeit,titel,bild_pfad=None,animation=True):
        super().__init__(name,leben,bild_pfad)
        self.main_charakter_position_y = main_charakter_position_y
        self.main_charakter_position_x = main_charakter_position_x
        self.spezial_faehigkeit = spezial_faehigkeit
        self.titel = titel
        self.schaut_links = False
        self.bilder = None #liste mit den 3 bildern (stehen, lauf1, lauf2), wird erst beim ersten zeichnen geladen
        self.geht = False #True wenn sich die figur gerade bewegt
        self.schritt = 0 #welcher der 4 schritte gerade dran ist (0 bis 3)
        self.lauf_zeit = 0 #zeit seit dem letzten bildwechsel
        self.animation= animation
        
    def __str__(self):
        return f"{self.name} hat {self.leben} Leben. Hat die Spezialfähigkeit: {self.spezial_faehigkeit}. \nMotiv: {self.titel}"



    def bewegen(self,zeit_pro_frame):

        speed = 300 #pixel pro sekunde
        alt_x = self.main_charakter_position_x #position vor dem bewegen merken
        alt_y = self.main_charakter_position_y
        global keys
        keys = py.key.get_pressed() #habe ich von der https://www.pygame.org/docs/ seite. ander als her greiters KEYUP KEYDOWN zum PINGPONG funktioniert gut aber hab das system verstanden

        richtung_x = 0 #-1 = links, 1 = rechts, 0 = nicht
        richtung_y = 0 #-1 = hoch, 1 = runter, 0 = nicht

        #mit "or" zaehlt W + Pfeil hoch nur einmal, sonst waere man doppelt so schnell
        if keys[py.K_w] or keys[py.K_UP]:
            richtung_y -= 1

        if keys[py.K_s] or keys[py.K_DOWN]:
            richtung_y += 1

        if keys[py.K_a] or keys[py.K_LEFT]:
            richtung_x -= 1
            self.schaut_links = True

        if keys[py.K_d] or keys[py.K_RIGHT]:
            richtung_x += 1
            self.schaut_links = False

        if richtung_x != 0 and richtung_y != 0: #schraeg: sonst waere man ca. 1,4 mal so schnell
            speed = speed * 0.707 #damit schraeg genauso schnell ist wie geradeaus

        self.main_charakter_position_x += richtung_x * speed * zeit_pro_frame
        self.main_charakter_position_y += richtung_y * speed * zeit_pro_frame

        if self.main_charakter_position_x != alt_x or self.main_charakter_position_y != alt_y: #hat sich die position geaendert?
            self.geht = True #ja, figur laeuft
        else:
            self.geht = False #nein, figur steht

        if self.geht:
            self.lauf_zeit = self.lauf_zeit + zeit_pro_frame #zeit hochzaehlen solange die figur laeuft
            if self.lauf_zeit >= 0.075: #0.075 sekunden = 75 millisekunden, kleiner = schnellere beine
                self.lauf_zeit = 0 #zeit zuruecksetzen
                self.schritt = (self.schritt + 1) % 4 #naechster schritt, nach 3 wieder 0 (% = rest der division)
        else:
            self.schritt = 0 #figur steht: wieder standbild
            self.lauf_zeit = 0


    def zeichnen(self, screen, kamera_x, kamera_y): 
        if self.bild is None:
            bild = py.image.load(self.bild_pfad).convert_alpha()
            self.bild = py.transform.scale(bild, (64, 64))

        if self.bilder is None: #sind die 3 bilder noch nicht geladen?
            if self.animation:
                pfade = [self.bild_pfad, #platz 0: stehen
                        self.bild_pfad.replace(".png", "_lauf1.png"), #platz 1: linker fuss, aus johannes.png wird johannes_lauf1.png
                        self.bild_pfad.replace(".png", "_lauf2.png")] #platz 2: rechter fuss

            else:
                pfade =[self.bild_pfad,self.bild_pfad,self.bild_pfad,]


            self.bilder = [] #leere liste, wird gleich gefuellt
            for pfad in pfade: #wiederholt sich 1x pro pfad, also 3x
                bild = py.image.load(pfad).convert_alpha() #bild laden mit durchsichtigkeit
                self.bilder.append(py.transform.scale(bild, (64, 64))) #auf 64x64 setzen und hinten an die liste haengen

        reihenfolge = [0, 1, 0, 2] #welches bild bei welchem schritt: stehen, links, stehen, rechts
        bild_nummer = reihenfolge[self.schritt] #nummer fuer den aktuellen schritt holen
        aktuelles_bild = py.transform.flip(self.bilder[bild_nummer], self.schaut_links, False) #bild mit dieser nummer holen und spiegeln

        x = self.main_charakter_position_x
        y = self.main_charakter_position_y
        self.rect = aktuelles_bild.get_rect(topleft=(x, y))

        #Weltposition - Kamera = Kamera wird miteinbezogen, damit der Charakter dennoch auf der Ursprungsposition spawnt
        screen.blit(aktuelles_bild, (x - kamera_x, y - kamera_y))


#lass dir von der ki ausgeben auf welcher x/y position die charaktere sitzen im Klassenzimmer muss die manuell oder per ki aendern!!!! brauche die feur die objekte

charakter1_Elias = Hauptcharaktere("Elias",50, 2058,784,"'Claude ist dein Freund und Helfer'","Wahrlich gefürchtet unter den Betriebssystemen!",charakter_bilder + "elias.png") #testcharakter OBJEKT ist die figur von ki def zeichnen 
charakter2_Thomas = Hauptcharaktere("Thomas",50, 2058,784,"Digga, was ist das für ne Scheiße", "MacOS größter Feind",charakter_bilder + "thomas.png")
charakter3_Oemer = Hauptcharaktere("Ömer",50, 2058,784,"Boah das ist schlau. 'Proceeds to shake your hand'", "Destroyer of Betriebssysteme",charakter_bilder + "oemer.png")
charakter4_Popohannes = Hauptcharaktere("Popohannes",50, 2058,784,"Keine Lust mehr, ich fahr nachhause", "Interessieren Betriebssysteme die Bohne. Deshalb kämpft er gegen sie", charakter_bilder + "johannes.png")
charakter5_David = Hauptcharaktere("David",50, 2058,784,"Nicht verfügbar","Seine einzige Furcht ist Mathe.",charakter_bilder + "david.png")
charakter6_Anes = Hauptcharaktere("Anes",50, 2058,784,"Nicht verfügbar", "Isst Betriebssysteme zum Frühstück", charakter_bilder + "anes.png")
charakter7_Serhat = Hauptcharaktere("Serhat",50, 2058,784,"Nicht verfügbar", "Nicht verfügbar",charakter_bilder + "serhat.png")
charakter8_Juliana = Hauptcharaktere("Juliana",50, 2058,784,"Nicht verfügbar","Nicht verfügbar",charakter_bilder + "juliana.png")
charakter9_Vanessa = Hauptcharaktere("Vanessa",50, 2058,784,"Nicht verfügbar","Nicht verfügbar",charakter_bilder + "vanessa.png")
charakter10_Fatmaguel = Hauptcharaktere("Fatmagül",50, 2058,784,"Nicht verfügbar","Nicht verfügbar",charakter_bilder + "fatmaguel.png")
narrator_stampfl = Hauptcharaktere("Stampf",0,2058,2221,"Freundin von Gut und Böse","Nichts geht über ein bisschen Wirtschaftsinformatik und eine Kippe", charakter_bilder+ "rita.png")

#alle charaktere spawnen natuerlich dann am gleichen ort in der welt nur fuers klassenzimmer!

class Gegner_Klein(Hauptcharaktere):
    def __init__(self,name,leben,main_charakter_position_y,main_charakter_position_x,spezial_faehigkeit,titel,bild_pfad=None,animation=False):
        super().__init__(name,leben,main_charakter_position_y,main_charakter_position_x,spezial_faehigkeit,titel, bild_pfad,animation)
        

    def __str__(self):
        return f"Das ist {self.name}. Es hat {self.leben} Leben. Titel: {self.titel}."

gegner_klein1_debian=Gegner_Klein("Linux Debian",16,rnd.randint(1200,1471),rnd.randint(3057,3313),None,"Mother of Mint and Ubuntu",boesewichte_bilder + "gegner_stage1/debian.png",animation=False )
gegner_klein2_arch=Gegner_Klein("Linux Arch",24,rnd.randint(1252,1426),rnd.randint(1666,2302),None,"Even the mighty ones tremble of fear infront of its strength",boesewichte_bilder + "gegner_stage1/arch.png",animation=False )
gegner_klein3_redhat=Gegner_Klein("Linux Redhat",20,rnd.randint(1200,1471),rnd.randint(2575,2832),None, "OS of chaos",boesewichte_bilder + "gegner_stage1/redhat.png",animation=False )

class Boesewichte(Hauptcharaktere):
    def __init__(self,name,leben,main_charakter_position_y,main_charakter_position_x,spezial_faehigkeit,titel,bild_pfad=None,animation=False):
        super().__init__(name,leben,main_charakter_position_y,main_charakter_position_x,spezial_faehigkeit,titel,bild_pfad,animation)

boesewicht = Boesewichte("Pannosch",200,2010,3850,"Binärcode-Angriffe","Systemwiederherstellung wird erzwungen. Widerstand zwecklos", charakter_bilder + "pannosch.png",animation=False)
stage1_boesewicht = Boesewichte("Setup",100, 2010,4050, "Später","Später",boesewichte_bilder+"Stage1_Downloads/Boss_Setup/setup.png",animation=False)

leben_voll = py.image.load("images/herzcontainer/herzcontainer_voll.png")
leben_leer = py.image.load("images/herzcontainer/herzcontainer_leer.png")
animation_angreifen = py.image.load("Assets_Elias/schlagen_faust/schlag_animation.png")
animation_verteidigen =py.image.load("Assets_Elias/schlagen_faust/schild_animation.png")
hintergrund_texte=py.image.load("Assets_Elias/hintergrund_texte/textbox_mittel.png")

#das hier falls benoetigt bitte verwenden. Fuer Einheitlichkeit
def textausgabe(screen,text_ausgabe,hintergrund_textausgabe): #einheitliche textausgabe bzgl position, stil und farbe!!!
    font=py.font.SysFont(None,28, 28)
    text=font.render(text_ausgabe,True,schwarz)
    screen.blit(hintergrund_textausgabe,[47,870])
    screen.blit(text,[65,880])
    return text

def leben_anzeigen(leben,lebens_anzahl):
#junge ich bin so ein geiler ficker alles hier ohne ki gemacht bis auf die png boah alter bin ich geil holy shit fuck WI ich werd software engineer!!!! image laod von der pygame webseite hahahah i love it here <3

    if lebens_anzahl <=50 and lebens_anzahl>40:
        anzahl_herzen = 5
        
    elif lebens_anzahl <=40 and lebens_anzahl>30:
        anzahl_herzen = 4
        anzahl_herzen_leer = 1        

    elif lebens_anzahl <=30 and lebens_anzahl>20:
        anzahl_herzen = 3
        anzahl_herzen_leer = 2  

    elif lebens_anzahl <=20 and lebens_anzahl>10:
        anzahl_herzen = 2
        anzahl_herzen_leer = 3

    elif lebens_anzahl <=10:
        anzahl_herzen = 1
        anzahl_herzen_leer = 4


    for i in range(1,anzahl_herzen+1):
        leben.blit(leben_voll,[0+i *45,30])
    if lebens_anzahl <= 40:
        for e in range(1,anzahl_herzen_leer+1):
            leben.blit(leben_leer,[0+i*45+45*e,30])

def bewegen_gegner(gegner_pos,charakter_pos,geschwindigkeit,bosse_range): #urspruenglicher versuch mit move_ip nichts funktioniert. 

    distanz_x= charakter_pos.main_charakter_position_x -gegner_pos.main_charakter_position_x
    distanz_y=charakter_pos.main_charakter_position_y -gegner_pos.main_charakter_position_y
    distanz_zum_verfolgen = 150

    if bosse_range =="ja":
        distanz_zum_verfolgen= 650


    if abs(distanz_y)<= distanz_zum_verfolgen and abs(distanz_x)<=distanz_zum_verfolgen:

        if distanz_x>0:
            gegner_pos.schaut_links=False
            gegner_pos.main_charakter_position_x+=geschwindigkeit

        elif distanz_x<0:
            gegner_pos.schaut_links=True
            gegner_pos.main_charakter_position_x-=geschwindigkeit

        if distanz_y>0:
            gegner_pos.main_charakter_position_y+=geschwindigkeit
        
        elif distanz_y<0:
            gegner_pos.main_charakter_position_y-=geschwindigkeit

def angreifen_hauptcharakter(screen,charakter,schaden_hauptcharakter,leben_gegner,position_x_angriff,position_y_angriff,taetigkeit,charakter_angriff_x_animation,charakter_angriff_y_animation):

    if abs(position_x_angriff) <= 100 and abs(position_y_angriff) <=100:
        if taetigkeit.type==py.KEYDOWN and taetigkeit.key==py.K_e:
            leben_gegner -= schaden_hauptcharakter
            if charakter.schaut_links==False:
                screen.blit(animation_angreifen,[charakter_angriff_x_animation,charakter_angriff_y_animation])

            elif charakter.schaut_links==True:
                animation_angreifen_links = py.transform.flip(animation_angreifen,True,False)
                screen.blit(animation_angreifen_links,[charakter_angriff_x_animation,charakter_angriff_y_animation])
                
            
    return leben_gegner
    

def angreifen_gegner(schaden_gegner,leben_held,position_x_angriff,position_y_angriff, bosse_schaden, cooldown_angriffe,bosse_cooldown,letztes_mal_schaden_genommen):

    zeitmessen_angriffe_durchgehend = py.time.get_ticks()

    if bosse_cooldown == "ja":
        cooldown_angriffe*=1.5 #laenger cooldown fuer bosse schaden, deswegen eigenen parameter

    if zeitmessen_angriffe_durchgehend-letztes_mal_schaden_genommen>=cooldown_angriffe:
           
        if bosse_schaden =="ja":
            schaden_gegner *=2 #bosse machen doppelt damage, fuer den anfang zumindest :)

        if abs(position_x_angriff) <= 50 and abs(position_y_angriff) <=50:

            leben_held -= schaden_gegner
            letztes_mal_schaden_genommen=zeitmessen_angriffe_durchgehend

#im fachjargon heißt eine zeitraffer in der man keinen damage erhalten kann "invicibility frame"

    return leben_held, letztes_mal_schaden_genommen

def verteidigen(screen,pos_verteidigen_schild_x,pos_verteidigen_schild_y,verteidigen_aktiv,schaden_verteidigen,SCHADEN_NICHT_VERANDERN): 

    if keys[py.K_q]:
        verteidigen_aktiv = True # verteidigen_aktiv == True -.- bruh
        if verteidigen_aktiv == True:
            schaden_verteidigen = 0
            screen.blit(animation_verteidigen,[pos_verteidigen_schild_x,pos_verteidigen_schild_y])
                    
 

    if not keys[py.K_q]:
        verteidigen_aktiv = False
        schaden_verteidigen = SCHADEN_NICHT_VERANDERN
        #aendern schaden kalkulation passt so oder so?????????

    return schaden_verteidigen,verteidigen_aktiv
