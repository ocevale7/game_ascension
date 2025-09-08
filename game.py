import pygame
from player import *
from blocs import *
from decos import *
from build import build
from projectile import *
from monsters import *
from heal import *
from dommage_blocs import *
from spe import *

class Game():

    def __init__(self,screen):

        self.gravity_norm = 4
        self.gravity_water = 4
        
        self.gravity = self.gravity_norm

        self.screen = screen

        self.pressed = {}
        self.co = {
            "x" : 0,
            "y" : 0}

        self.dommage_bat = 20
        self.dommage_spike = 10
        self.dommage_tireur = 0
        self.dommage_zombie = 20
        self.dommage_water = 5
        self.dommage_piranha = 20

        self.tireur_direction = 0 # 0:left, 1:right, 2:top, 3:down

        self.player = player(self,self.screen)
        self.hit_box_head_player = hit_box_head_player(self,self.screen)

        self.all = pygame.sprite.Group()

        #Projectile
        self.all_projectiles = pygame.sprite.Group()

        self.all_projectiles_tireurs = pygame.sprite.Group()

        #Blocs
        self.all_red_brique = pygame.sprite.Group()
        self.all_brown_brique = pygame.sprite.Group()
        self.all_dirt = pygame.sprite.Group()
        self.all_grass = pygame.sprite.Group()
        self.all_minerai = pygame.sprite.Group()
        self.all_noir = pygame.sprite.Group()
        self.all_feuille_vertes = pygame.sprite.Group()
        self.all_buche_vertes = pygame.sprite.Group()
        self.all_feuille_roses = pygame.sprite.Group()
        self.all_buche_roses = pygame.sprite.Group()
        self.all_feuille_pins = pygame.sprite.Group()
        self.all_buche_pins = pygame.sprite.Group()
        
        self.all_blocs = pygame.sprite.Group()

        #Decos
        self.all_herbes = pygame.sprite.Group()
        self.all_herbes_fleurs = pygame.sprite.Group()
        self.all_water = pygame.sprite.Group()
        self.all_dalle_water = pygame.sprite.Group()

        self.all_decos = pygame.sprite.Group()

        #Monstres
        self.all_bats = pygame.sprite.Group()

        self.all_tireurs_left = pygame.sprite.Group()
        self.all_tireurs_right = pygame.sprite.Group()
        self.all_tireurs_top = pygame.sprite.Group()
        self.all_tireurs_down = pygame.sprite.Group()
        self.all_tireurs = pygame.sprite.Group()

        self.all_zombies = pygame.sprite.Group()

        self.all_piranhas = pygame.sprite.Group()

        self.all_monsters = pygame.sprite.Group()

        #Soins
        self.all_medkits = pygame.sprite.Group()
        self.all_bandages = pygame.sprite.Group()

        self.all_heal = pygame.sprite.Group()

        #Degats blocs
        self.all_spikes_top = pygame.sprite.Group()
        self.all_spikes_down = pygame.sprite.Group()
        self.all_spikes_right = pygame.sprite.Group()
        self.all_spikes_left = pygame.sprite.Group()
        self.all_spikes = pygame.sprite.Group()
        
        self.all_dommage_blocs = pygame.sprite.Group()

        #Spe
        self.all_stars = pygame.sprite.Group()

        #Build
        self.build = build(self)

        self.all.add(self.all_projectiles)
        self.all.add(self.all_projectiles_tireurs)
        self.all.add(self.all_decos)
        self.all.add(self.all_blocs)
        self.all.add(self.all_monsters)
        self.all.add(self.all_heal)
        self.all.add(self.all_dommage_blocs)

        ###

        self.red_brique = red_brique(self)
        self.brown_brique = brown_brique(self)
        self.dirt = dirt(self)
        self.grass = grass(self)
        self.minerai = minerai(self)
        self.noir = noir(self)
        self.feuille_verte = feuille_verte(self)
        self.buche_verte = buche_verte(self)
        self.feuille_rose = feuille_rose(self)
        self.buche_rose = buche_rose(self)
        self.feuille_pin = feuille_pin(self)
        self.buche_pin = buche_pin(self)

        self.herbe = herbe(self)
        self.herbe_fleurs = herbe_fleurs(self)
        self.water = water(self)
        self.dalle_water = dalle_water(self)

        self.bat_horiz = bat_horiz(self)
        self.bat_vert = bat_vert(self)
        self.tireur_left = tireur_left(self)
        self.tireur_right = tireur_right(self)
        self.tireur_top = tireur_top(self)
        self.tireur_down = tireur_down(self)
        self.zombie = zombie(self)
        self.piranha_vert = piranha_vert(self)
        self.piranha_horiz = piranha_horiz(self)

        self.bullet = bullet(self)
        self.bullet_tireur = bullet_tireur(self)

        self.medkit = medkit(self)
        self.bandage = bandage(self)

        self.spike_top = spike_top(self)
        self.spike_down = spike_down(self)
        self.spike_right = spike_right(self)
        self.spike_left = spike_left(self)

        self.star = star(self)

    def lunch_red_brique(self):
        self.all_red_brique.add(red_brique(self))
    def lunch_brown_brique(self):
        self.all_brown_brique.add(brown_brique(self))
    def lunch_dirt(self):
        self.all_dirt.add(dirt(self))
    def lunch_grass(self):
        self.all_grass.add(grass(self))
    def lunch_minerai(self):
        self.all_minerai.add(minerai(self))
    def lunch_noir(self):
        self.all_noir.add(noir(self))
    def lunch_feuille_verte(self):
        self.all_feuille_vertes.add(feuille_verte(self))
    def lunch_buche_verte(self):
        self.all_buche_vertes.add(buche_verte(self))
    def lunch_feuille_rose(self):
        self.all_feuille_roses.add(feuille_rose(self))
    def lunch_buche_rose(self):
        self.all_buche_roses.add(buche_rose(self))
    def lunch_feuille_pin(self):
        self.all_feuille_pins.add(feuille_pin(self))
    def lunch_buche_pin(self):
        self.all_buche_pins.add(buche_pin(self))

    def lunch_herbe(self):
        self.all_herbes.add(herbe(self))
    def lunch_herbe_fleurs(self):
        self.all_herbes_fleurs.add(herbe_fleurs(self))
    def lunch_water(self):
        self.all_water.add(water(self))
    def lunch_dalle_water(self):
        self.all_dalle_water.add(dalle_water(self))

    def lunch_bat_horiz(self):
        self.all_bats.add(bat_horiz(self))
    def lunch_bat_vert(self):
        self.all_bats.add(bat_vert(self))
    def lunch_tireur_left(self):
        self.all_tireurs_left.add(tireur_left(self))
    def lunch_tireur_right(self):
        self.all_tireurs_right.add(tireur_right(self))
    def lunch_tireur_top(self):
        self.all_tireurs_top.add(tireur_top(self))
    def lunch_tireur_down(self):
        self.all_tireurs_down.add(tireur_down(self))
    def lunch_zombie(self):
        self.all_zombies.add(zombie(self))
    def lunch_piranha_vert(self):
        self.all_piranhas.add(piranha_vert(self))
    def lunch_piranha_horiz(self):
        self.all_piranhas.add(piranha_horiz(self))

    def lunch_projectile(self):
        self.all_projectiles.add(bullet(self))
    def lunch_projectile_tireur(self):
        self.all_projectiles_tireurs.add(bullet_tireur(self))

    def lunch_medkit(self):
        self.all_medkits.add(medkit(self))
    def lunch_bandage(self):
        self.all_bandages.add(bandage(self))

    def lunch_spike_top(self):
        self.all_spikes_top.add(spike_top(self))
    def lunch_spike_down(self):
        self.all_spikes_down.add(spike_down(self))
    def lunch_spike_right(self):
        self.all_spikes_right.add(spike_right(self))
    def lunch_spike_left(self):
        self.all_spikes_left.add(spike_left(self))

    def lunch_star(self):
        self.all_stars.add(star(self))

    def check_collision(self,sprite,group):
        return pygame.sprite.spritecollide(sprite, group, False, collided = None)

    def check_collision_sprite(self,sprite_1,sprite_2):
        return pygame.sprite.collide_rect(sprite_1,sprite_2)
