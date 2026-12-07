import pygame as py
import cv2 as cv



#farben 
weiss = (255,255,255)
schwarz= (0,0,0)
gruen = (0,255,0)
rot = (255,0,0)
blau = (0,0,255)


#charaktere erstellung mit name, leben als Oberklasse!!!
#unterklassen sind gegner, bosse, hauptcharaktere

class Charaktere: #Oberklasse!

    def __init__(self,name,leben): #das mit der besonderen faehigkeit bauen wir nicht bei 'allen charakteren' sonderlichen aus. is nicht der sinn so zu uebertreiben
        self.name = name
        self.leben = leben
        
        


class Hauptcharaktere(Charaktere):

    def __init__(self,name,leben,main_charakter_position_y,main_charakter_position_x,spezial_faehigkeit,):
        super().__init__(name,leben)
        self.main_charakter_position_y = main_charakter_position_y
        self.main_charakter_position_x = main_charakter_position_x
        self.spezial_faehigkeit = spezial_faehigkeit
        

    def __str__(self):
        return f"Charakter blablabla, er macht blablabla und hat blabla viele leben"


    def bewegen(self,zeit_pro_frame):


        keys = py.key.get_pressed() #habe ich von der https://www.pygame.org/docs/ seite. ander als her greiters KEYUP KEYDOWN zum PINGPONG

        if keys[py.K_w]:
            self.main_charakter_position_y -=100 *zeit_pro_frame

        if keys[py.K_s]:
            self.main_charakter_position_y +=100 *zeit_pro_frame

        if keys[py.K_a]:
            self.main_charakter_position_x -=100 *zeit_pro_frame
        
        if keys[py.K_d]:
            self.main_charakter_position_x +=100 *zeit_pro_frame



    def zeichnen(self, screen): #von ki erstellt, für elias zum ersetzen frueher oder spaeter

        x = self.main_charakter_position_x
        y = self.main_charakter_position_y

        # Kopf
        py.draw.rect(screen, (255, 180, 120),
                 (x + 5, y, 30, 20))

        # Augen
        py.draw.rect(screen, (0, 0, 0),
                 (x + 11, y + 7, 5, 5))
        py.draw.rect(screen, (0, 0, 0),
                (x + 25, y + 7, 5, 5))

        # Körper
        py.draw.rect(screen, (0, 100, 255),
                (x + 5, y + 20, 30, 25))

        # Beine
        py.draw.rect(screen, (50, 50, 50),
                (x + 7, y + 45, 10, 10))

        py.draw.rect(screen, (50, 50, 50),
                 (x + 23, y + 45, 10, 10))
        
charakter1 = Hauptcharaktere("test",23, 500,1000,"später dann") #testcharakter OBJEKT ist die figur von ki def zeichnen

#class Gegner_Klein:

#class Boesewichte:


