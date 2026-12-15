import pygame as py

class Raum:
    def __init__(self, bild_pfad, kamera_x, kamera_y):
        self.bild = py.image.load(bild_pfad)
        self.kamera_x = kamera_x
        self.kamera_y = kamera_y

        #raster laden: sagt uns wo in der welt boden, wand oder hindernis ist
        raster_pfad = bild_pfad.replace(".png", "_raster.txt") #aus welt_stage1.0.png wird welt_stage1.0_raster.txt
        with open(raster_pfad) as datei: #textdatei oeffnen, wird danach automatisch wieder geschlossen
            self.raster = datei.read().splitlines() #liste: eine zeile der datei = ein text

    def zeichnen(self, screen):
        screen.blit(self.bild, (-self.kamera_x, -self.kamera_y))

    #prueft ob an der stelle x/y boden ist, brauchen wir fuer die kollision
    def ist_frei(self, x, y):
        spalte = int(x // 48) #eine kachel ist 48 pixel breit, // = teilen ohne rest
        zeile = int(y // 48)
        return self.raster[zeile][spalte] == "." #True = boden, False = wand (#) oder hindernis (R)

    #prueft die 4 ecken um die fuesse der figur, True wenn alle am boden sind
    def fuesse_frei(self, x, y):
        return (self.ist_frei(x + 18, y + 48) and self.ist_frei(x + 46, y + 48)
                and self.ist_frei(x + 18, y + 62) and self.ist_frei(x + 46, y + 62))

#Hier wird eine zufaellige Ansicht der ersten Stage gewaehlt, damit man nicht immer die gleiche Map spielen muss
stage_1 = [ #jede welt: (bildpfad, start_x, start_y) der figur im anfangsraum
    ('Assets_Elias/Raeume/stage1/welt_stage1.0.png', 784, 2058),
    ('Assets_Elias/Raeume/stage1/welt_stage1.1.png', 784, 2058),
    ('Assets_Elias/Raeume/stage1/welt_stage1.2.png', 3856, 2320),
]

stage_2 = [
    ('Assets_Elias/Raeume/stage2/welt_stage2.0.png', 1008, 1312),
    ('Assets_Elias/Raeume/stage2/welt_stage2.1.png', 1008, 2176),
    ('Assets_Elias/Raeume/stage2/welt_stage2.2.png', 3984, 2176),
]

stage_3 = [ #jede welt: (bildpfad, start_x, start_y)
    ('Assets_Elias/Raeume/stage3/welt_stage3.0.png', 1008, 2176),
    ('Assets_Elias/Raeume/stage3/welt_stage3.1.png', 3984, 2176),
    ('Assets_Elias/Raeume/stage3/welt_stage3.2.png', 1008, 1312),
]

stage_4 = [
    ('Assets_Elias/Raeume/stage4/welt_stage4.0.png', 3984, 2176),
    ('Assets_Elias/Raeume/stage4/welt_stage4.1.png', 1008, 1312),
    ('Assets_Elias/Raeume/stage4/welt_stage4.2.png', 1008, 2176),
]

stage_5 = [
    ('Assets_Elias/Raeume/stage5/welt_stage5.0.png', 1008, 2176),
    ('Assets_Elias/Raeume/stage5/welt_stage5.1.png', 1008, 928),
    ('Assets_Elias/Raeume/stage5/welt_stage5.2.png', 4080, 2272),
]