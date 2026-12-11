import pygame as py
#import cv2 as cv, fuer später, falls wir videos einfuehren wollen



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

charakter_bilder = "Assets_Elias/Charaktere/" #Kurzschreibweise für den Pfad zum Ordner, damit wir nicht bei jedem Charakter den ganzen Pfad ewig lang stehen haben

class Hauptcharaktere(Charaktere): #unterklasse hauptcharaktere

    def __init__(self,name,leben,main_charakter_position_y,main_charakter_position_x,spezial_faehigkeit,titel,bild_pfad=None):
        super().__init__(name,leben,bild_pfad)
        self.main_charakter_position_y = main_charakter_position_y
        self.main_charakter_position_x = main_charakter_position_x
        self.spezial_faehigkeit = spezial_faehigkeit
        self.titel = titel
        self.schaut_links = False   
        
        
    def __str__(self):
        return f"{self.name} hat {self.leben} Leben. \nHat die Spezialfähigkeit: {self.spezial_faehigkeit}. \nMotiv: {self.titel}"



    def bewegen(self,zeit_pro_frame):


        keys = py.key.get_pressed() #habe ich von der https://www.pygame.org/docs/ seite. ander als her greiters KEYUP KEYDOWN zum PINGPONG funktioniert gut aber hab das system verstanden

        if keys[py.K_w]:
            self.main_charakter_position_y -=100 *zeit_pro_frame

        if keys[py.K_s]:
            self.main_charakter_position_y +=100 *zeit_pro_frame

        if keys[py.K_a]:
            self.main_charakter_position_x -=100 *zeit_pro_frame
            self.schaut_links = True

        if keys[py.K_d]:
            self.main_charakter_position_x +=100 *zeit_pro_frame
            self.schaut_links = False

        if keys[py.K_UP]:
            self.main_charakter_position_y -=100 *zeit_pro_frame
        
        if keys[py.K_DOWN]:
            self.main_charakter_position_y +=100 *zeit_pro_frame
        
        if keys[py.K_LEFT]:
            self.main_charakter_position_x -=100 *zeit_pro_frame
            self.schaut_links = True
                
        if keys[py.K_RIGHT]:
            self.main_charakter_position_x +=100 *zeit_pro_frame
            self.schaut_links = False



    def zeichnen(self, screen, kamera_x, kamera_y): 
        if self.bild is None:
            bild = py.image.load(self.bild_pfad).convert_alpha()
            self.bild = py.transform.scale(bild, (64, 64))

        aktuelles_bild = py.transform.flip(self.bild, self.schaut_links, False)

        x = self.main_charakter_position_x
        y = self.main_charakter_position_y
        self.rect = aktuelles_bild.get_rect(topleft=(x, y))

        #Weltposition - Kamera = Kamera wird miteinbezogen, damit der Charakter dennoch auf der Ursprungsposition spawnt
        screen.blit(aktuelles_bild, (x - kamera_x, y - kamera_y))


#lass dir von der ki ausgeben auf welcher x/y position die charaktere sitzen im Klassenzimmer muss die manuell oder per ki aendern!!!! brauche die feur die objekte

charakter1_Elias = Hauptcharaktere("Elias",50, 2058,784,"'Claude ist dein Freund und Helfer'","Wahrlich gefürchtet unter den Betriebssystemen!",charakter_bilder + "elias.png") #testcharakter OBJEKT ist die figur von ki def zeichnen 
charakter2_Thomas = Hauptcharaktere("Thomas",50, 2058,784,"Digga, was ist das für ne Scheiße", "MacOS größter Feind",charakter_bilder + "thomas.png")
charakter3_Ömer = Hauptcharaktere("Ömer",50, 2058,784,"Boah das ist schlau. 'Proceeds to shake your hand'", "Destroyer of Betriebssysteme",charakter_bilder + "oemer.png")
charakter4_Popohannes = Hauptcharaktere("Popohannes",30, 2058,784,"Keine Lust mehr, ich fahr nachhause", "Ihn interessieren Betriebssysteme die Bohne. Deshalb kämpft er gegen sie.", charakter_bilder + "johannes.png")
charakter5_David = Hauptcharaktere("David",50, 2058,784,"Nicht verfügbar","Seine einzige Furcht ist Mathe.",charakter_bilder + "david.png")
charakter6_Anes = Hauptcharaktere("Anes",50, 2058,784,"Nicht verfügbar", "Isst Betriebssysteme zum Frühstück", charakter_bilder + "anes.png")
charakter7_Serhat = Hauptcharaktere("Serhat",50, 2058,784,"Nicht verfügbar", "Nicht verfügbar",charakter_bilder + "serhat.png")
charakter8_Juliana = Hauptcharaktere("Juliana",40, 2058,784,"Nicht verfügbar","Nicht verfügbar",charakter_bilder + "juliana.png")
charakter9_Vanessa = Hauptcharaktere("Vanessa",40, 2058,784,"Nicht verfügbar","Nicht verfügbar",charakter_bilder + "vanessa.png")
charakter10_Fatmagül = Hauptcharaktere("Fatmagül",40, 2058,784,"Nicht verfügbar","Nicht verfügbar",charakter_bilder + "fatmaguel.png")

#alle charaktere spawnen natürlich dann am gleichen ort in der welt nur fürs klassenzimmer!

#class Gegner_Klein:

#class Boesewichte:
class Boesewichte(Hauptcharaktere):
    def __init__(self,name,main_charakter_position_y,main_charakter_position_x,spezial_faehigkeit,titel,bild_pfad=None):
        super().__init__(name,main_charakter_position_y,main_charakter_position_x,spezial_faehigkeit,titel,bild_pfad)

boesewicht = Boesewichte("Pannosch",500,1000,"Binärcode-Angriffe","Systemwiederherstellung wird erzwungen. Widerstand zwecklos", charakter_bilder + "pannosch.png")


#das hier falls benötigt bitte verwenden. Für Einheitlichkeit
def textausgabe(screen,text_ausgabe): #einheitliche textausgabe bzgl posiition, stil und farbe!!!
    font=py.font.SysFont(None,28, 28)
    text=font.render(text_ausgabe,True,schwarz) 
    screen.blit(text,[50,900])
    return text_ausgabe

leben_voll = py.image.load("images/herzcontainer/herzcontainer_voll.png")
leben_leer = py.image.load("images/herzcontainer/herzcontainer_leer.png")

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

    for e in range(1,anzahl_herzen_leer+1):
        leben.blit(leben_leer,[0+i*45+45*e,30])
  
def angreifen_maincharakter():
    return 0

def angreifen_gegner():
    return 0

def verdeitigen():
    return 0