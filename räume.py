import pygame as py

class Raum:
    def __init__(self, bild_pfad, kamera_x, kamera_y):
        self.bild = py.image.load(bild_pfad)
        self.kamera_x = kamera_x
        self.kamera_y = kamera_y

    def zeichnen(self, screen):
        screen.blit(self.bild, (-self.kamera_x, -self.kamera_y))

#Hier wird eine zufällige Ansicht der ersten Stage gewählt, damit man nicht immer die gleiche Map spielen muss
stage_1 = [ #jede welt: (bildpfad, start_x, start_y) der figur im anfangsraum
    ('Assets_Elias/Räume/stage1/welt_stage1.0.png', 784, 2058),
    ('Assets_Elias/Räume/stage1/welt_stage1.1.png', 784, 2058),
    ('Assets_Elias/Räume/stage1/welt_stage1.2.png', 3856, 2320),
]