import pygame as py

class Raum:
    def __init__(self, bild_pfad, kamera_x, kamera_y):
        self.bild = py.image.load(bild_pfad)
        self.kamera_x = kamera_x
        self.kamera_y = kamera_y

    def zeichnen(self, screen):
        screen.blit(self.bild, (-self.kamera_x, -self.kamera_y))