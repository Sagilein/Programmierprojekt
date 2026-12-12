import pygame as py

class Raum:
    def __init__(self, bild_pfad, kamera_x, kamera_y):
        self.bild = py.image.load(bild_pfad)
        self.kamera_x = kamera_x
        self.kamera_y = kamera_y
        with open('Assets_Elias/Räume/welt_stage1_raster.txt') as datei:
            self.raster = datei.read().splitlines()

    def zeichnen(self, screen):
        screen.blit(self.bild, (-self.kamera_x, -self.kamera_y))

    def ist_frei(self, x, y):
        spalte = int(x // 48)
        zeile = int(y // 48)
        return self.raster[zeile][spalte] == "."
