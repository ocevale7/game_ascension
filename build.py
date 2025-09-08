from random import randint
from PIL import Image
import numpy as np

def dirt(game):
    _mine = randint(0,9)
    if _mine == 9:
        game.lunch_minerai()
    else:
        game.lunch_dirt()
    return None

def grass(game):
    _fleurs = randint(0,9)
    game.lunch_grass()
    game.co["y"] -= 40
    if _fleurs == 9:
        game.lunch_herbe_fleurs()
    else:
        game.lunch_herbe()
    return None

def spike_top(game):
    game.co["y"] += 30
    game.lunch_spike_top()
    return None

def spike_right(game):
    game.co["x"] += 30
    #A droite du bloc donc les pointes à gauche
    game.lunch_spike_right()
    return None

def spike_down(game):
    game.lunch_spike_down()
    return None

def spike_left(game):
    game.lunch_spike_left()
    return None

def build(game):
    im = Image.open("map/map1.png")

    tableau = np.array(im)
    hauteur,largeur,r = tableau.shape
    
    for colonne in range(largeur):
        for ligne in range(hauteur):
            game.co["x"] = colonne*40
            game.co["y"] = ligne*40
            couleur = ()
            for i in range(3):
                couleur += (tableau[ligne][colonne][i],)
            if couleur == (255,0,0):
                game.lunch_red_brique()
            elif couleur == (255,227,196):
                game.lunch_brown_brique()
            elif couleur == (127,51,0):
                dirt(game)
            elif couleur == (38,127,0):
                grass(game)
            elif couleur == (76,255,0):
                game.lunch_feuille_verte()
            elif couleur == (91,127,0):
                game.lunch_buche_verte()
            elif couleur == (87,0,127):
                game.lunch_feuille_rose()
            elif couleur == (127,0,0):
                game.lunch_buche_rose()
            elif couleur == (127,255,255):
                game.lunch_buche_pin()
            elif couleur == (0,127,127):
                game.lunch_feuille_pin()
            elif couleur == (0,38,255):
                game.lunch_water()
            elif couleur == (64,64,64):
                spike_top(game)
            elif couleur == (65,65,65):
                spike_left(game)
            elif couleur == (66,66,66):
                spike_down(game)
            elif couleur == (67,67,67):
                spike_right(game)
            elif couleur == (0,0,0):
                game.lunch_bat_vert()
            elif couleur == (1,1,1):
                game.lunch_bat_horiz()
            elif couleur == (255,0,110):
                game.lunch_medkit()
            elif couleur == (0,74,127):
                game.lunch_tireur_top()
            elif couleur == (1,75,128):
                game.lunch_tireur_right()
            elif couleur == (2,76,129):
                game.lunch_tireur_down()
            elif couleur == (3,77,130):
                game.lunch_tireur_left()
            elif couleur == (255,216,0):
                game.lunch_star()
            elif couleur == (0,255,144):
                game.lunch_zombie()
            elif couleur == (255,112,174):
                game.lunch_bandage()
            elif couleur == (255,80,0):
                game.lunch_piranha_horiz()
                game.lunch_water()
            elif couleur == (255,81,1):
                game.lunch_piranha_vert()
                game.lunch_water()

    game.all_blocs.add(game.all_red_brique)
    game.all_blocs.add(game.all_brown_brique)
    game.all_blocs.add(game.all_dirt)
    game.all_blocs.add(game.all_grass)
    game.all_blocs.add(game.all_minerai)
    game.all_blocs.add(game.all_noir)
    game.all_blocs.add(game.all_buche_vertes)
    game.all_blocs.add(game.all_feuille_vertes)
    game.all_blocs.add(game.all_buche_roses)
    game.all_blocs.add(game.all_feuille_roses)
    game.all_blocs.add(game.all_buche_pins)
    game.all_blocs.add(game.all_feuille_pins)

    game.all_decos.add(game.all_herbes_fleurs)
    game.all_decos.add(game.all_herbes)
    game.all_water.add(game.all_dalle_water)
    game.all_decos.add(game.all_water)
    
    game.all_tireurs.add(game.all_tireurs_top)
    game.all_tireurs.add(game.all_tireurs_down)
    game.all_tireurs.add(game.all_tireurs_right)
    game.all_tireurs.add(game.all_tireurs_left)

    game.all_monsters.add(game.all_tireurs)
    game.all_monsters.add(game.all_bats)
    game.all_monsters.add(game.all_zombies)
    game.all_monsters.add(game.all_piranhas)

    game.all_heal.add(game.all_medkits)
    game.all_heal.add(game.all_bandages)

    game.all_spikes.add(game.all_spikes_top)
    game.all_spikes.add(game.all_spikes_down)
    game.all_spikes.add(game.all_spikes_right)
    game.all_spikes.add(game.all_spikes_left)

    game.all_dommage_blocs.add(game.all_spikes)

    game.all_decos.add(game.all_stars)

    
