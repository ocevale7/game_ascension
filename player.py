import pygame
        
class player(pygame.sprite.Sprite):

    def __init__(self,game,screen):
        
        super().__init__()
        self.game = game
        self.screen = screen

        self.pv = 100
        
        self.velocity_norm = 4
        self.velocity_water = 4
        self.velocity = self.velocity_norm
        
        self.jump_velocity_norm = 8
        self.jump_velocity_water = 6
        self.jump_velocity = self.jump_velocity_norm

        self.durees_degats = 40
        self.temps_water = 0
        self.max_temps_water = 300
        
        self.hit = 0
        self.laps_hit = self.durees_degats

        self.direction = 0
        
        self.image_face = pygame.image.load('assets/perso_main/noir/face.png')
        self.image_fall_face = pygame.image.load('assets/perso_main/noir/tombe_face.png')
        self.image_jump_face = pygame.image.load('assets/perso_main/noir/jump_face.png')
        
        self.image_course1_right = pygame.image.load('assets/perso_main/noir/prof_marche_1_right.png')
        self.image_course2_right = pygame.image.load('assets/perso_main/noir/prof_marche_2_right.png')
        self.image_fall_right = pygame.image.load('assets/perso_main/noir/prof_fall_right.png')
        self.image_jump_right = pygame.image.load('assets/perso_main/noir/prof_jump_right.png')
        self.image_preparation_right = pygame.image.load('assets/perso_main/noir/prof_prepare_right.png')
        self.image_attente_right = pygame.image.load('assets/perso_main/noir/prof_1_right.png')
        
        self.image_course1_left = pygame.image.load('assets/perso_main/noir/prof_marche_1_left.png')
        self.image_course2_left = pygame.image.load('assets/perso_main/noir/prof_marche_2_left.png')
        self.image_fall_left = pygame.image.load('assets/perso_main/noir/prof_fall_left.png')
        self.image_jump_left = pygame.image.load('assets/perso_main/noir/prof_jump_left.png')
        self.image_preparation_left = pygame.image.load('assets/perso_main/noir/prof_prepare_left.png')
        self.image_attente_left = pygame.image.load('assets/perso_main/noir/prof_1_left.png')

        self.image_tire_1_left = pygame.image.load('assets/perso_main/noir/prof_charge_1_left.png')
        self.image_tire_1_right = pygame.image.load('assets/perso_main/noir/prof_charge_1_right.png')
        
        self.image_tire_2_left = pygame.image.load('assets/perso_main/noir/prof_charge_2_left.png')
        self.image_tire_2_right = pygame.image.load('assets/perso_main/noir/prof_charge_2_right.png')

        self.image_tire_3_left = pygame.image.load('assets/perso_main/noir/prof_charge_3_left.png')
        self.image_tire_3_right = pygame.image.load('assets/perso_main/noir/prof_charge_3_right.png')

        self.image_tire_4_left = pygame.image.load('assets/perso_main/noir/prof_charge_4_left.png')
        self.image_tire_4_right = pygame.image.load('assets/perso_main/noir/prof_charge_4_right.png')

        self.image_tire_left = pygame.image.load('assets/perso_main/noir/prof_tire_left.png')
        self.image_tire_right = pygame.image.load('assets/perso_main/noir/prof_tire_right.png')

        self.image = self.image_face
        
        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = screen.get_width()//2 + self.width//2
        self.rect.y = screen.get_height()//2 + self.height//2

        self.save_rect_x = self.rect.x
        self.save_rect_y = self.rect.y

    def walk(self,temps,walk_right,walk_left):

        temps = temps // 10
        t = int(str(temps)[-1])

        self.save_rect_x = self.rect.x
        self.save_rect_y = self.rect.y

        if walk_right and not(walk_left):
            self.direction = 1
            if t < 5:
                self.image = self.image_course1_right
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            else:
                self.image = self.image_course2_right
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y

        elif walk_left and not(walk_right):
            self.direction = 2
            if t < 5:
                self.image = self.image_course1_left
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            else:
                self.image = self.image_course2_left
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y

        else:
            if self.direction == 1:
                
                self.image = self.image_attente_right
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
        
            elif self.direction == 2:
                
                self.image = self.image_attente_left
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
                
            else:
                self.image = self.image_face
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y

    def prepare_jump(self):

        self.save_rect_x = self.rect.x
        self.save_rect_y = self.rect.y
        
        if self.direction == 1:
                
            self.image = self.image_preparation_right
            self.rect = self.image.get_rect()
            self.rect.x = self.save_rect_x
            self.rect.y = self.save_rect_y
    
        elif self.direction == 2:
            
            self.image = self.image_preparation_left
            self.rect = self.image.get_rect()
            self.rect.x = self.save_rect_x
            self.rect.y = self.save_rect_y
            
        else:
            
            self.image = self.image_face
            self.rect = self.image.get_rect()
            self.rect.x = self.save_rect_x
            self.rect.y = self.save_rect_y

    def jump(self):

        self.save_rect_x = self.rect.x
        self.save_rect_y = self.rect.y
        
        if self.direction == 1:
                
            self.image = self.image_jump_right
            self.rect = self.image.get_rect()
            self.rect.x = self.save_rect_x
            self.rect.y = self.save_rect_y
    
        elif self.direction == 2:
            
            self.image = self.image_jump_left
            self.rect = self.image.get_rect()
            self.rect.x = self.save_rect_x
            self.rect.y = self.save_rect_y
            
        else:
            self.image = self.image_jump_face
            self.rect = self.image.get_rect()
            self.rect.x = self.save_rect_x
            self.rect.y = self.save_rect_y

    def fall(self):

        self.save_rect_x = self.rect.x
        self.save_rect_y = self.rect.y

        if self.direction == 1:
                
            self.image = self.image_fall_right
            self.rect = self.image.get_rect()
            self.rect.x = self.save_rect_x
            self.rect.y = self.save_rect_y
    
        elif self.direction == 2:
            
            self.image = self.image_fall_left
            self.rect = self.image.get_rect()
            self.rect.x = self.save_rect_x
            self.rect.y = self.save_rect_y
            
        else:
            self.image = self.image_fall_face
            self.rect = self.image.get_rect()
            self.rect.x = self.save_rect_x
            self.rect.y = self.save_rect_y

    def prepare_tire(self,time):

        self.save_rect_x = self.rect.x
        self.save_rect_y = self.rect.y

        if self.direction == 2:
            if time < 10:
                self.image = self.image_tire_1_left
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            elif time < 20:
                self.image = self.image_tire_2_left
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            elif time < 30:
                self.image = self.image_tire_3_left
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            elif time < 40:
                self.image = self.image_tire_4_left
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            else:
                self.image = self.image_tire_left
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y

        elif self.direction == 1:
            if time < 10:
                self.image = self.image_tire_1_right
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            elif time < 20:
                self.image = self.image_tire_2_right
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            elif time < 30:
                self.image = self.image_tire_3_right
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            elif time < 40:
                self.image = self.image_tire_4_right
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
            else:
                self.image = self.image_tire_right
                self.rect = self.image.get_rect()
                self.rect.x = self.save_rect_x
                self.rect.y = self.save_rect_y
        
    def update_health_bar(self,surface,temps):
        
        if self.hit == 0:
            if self.game.check_collision(self,self.game.all_bats):
                self.pv -= self.game.dommage_bat
                self.hit = temps
                self.laps_hit += temps
            if self.game.check_collision(self,self.game.all_spikes):
                self.pv -= self.game.dommage_spike
                self.hit = temps
                self.laps_hit += temps
            if self.game.check_collision(self,self.game.all_tireurs):
                self.pv -= self.game.dommage_tireur
                self.hit = temps
                self.laps_hit += temps
            if self.game.check_collision(self,self.game.all_zombies):
                self.pv -= self.game.dommage_zombie
                self.hit = temps
                self.laps_hit += temps
            if self.game.check_collision(self,self.game.all_piranhas):
                self.pv -= self.game.dommage_piranha
                self.hit = temps
                self.laps_hit += temps
            if self.game.check_collision(self.game.hit_box_head_player,self.game.all_water) and self.temps_water >= 300:
                self.pv -= self.game.dommage_water
                self.hit = temps
                self.laps_hit += temps
        else:
            self.hit += 1

        if self.hit == self.laps_hit:
            self.hit = 0
            self.laps_hit = self.durees_degats
            
        bar_color = (255-(self.pv*2),self.pv*2,0)
        if bar_color[0] > 255:
            bar_color = (255,bar_color[1],0)
        if bar_color[1] < 0:
            bar_color = (bar_color[0],0,0)
        bar_position = [40,self.screen.get_height()-80,self.pv*3,10]
        
        pygame.draw.rect(surface, bar_color, bar_position)

    def update_water_bar(self,surface,temps):
        temps_color = temps
        if temps_color >= 255:
            temps_color = 255
        bar_color = (255-temps_color,255-temps_color,255)
        bar_position = [40,self.screen.get_height()-100,temps,10]

        pygame.draw.rect(surface, bar_color, bar_position)

    def remove(self,groupe):
        self.game.all_carres_move.remove(self)

    def bar_charge_saut(self,surface,taille):

        bar_color = (255-(taille//2),0,0)
        bar_position = [(self.rect.x + self.width + 10), ((self.rect.y + self.height//2)-taille//8), 4, (taille//4)]
        pygame.draw.rect(surface, bar_color, bar_position)

class hit_box_head_player(pygame.sprite.Sprite):

    def __init__(self,game,screen):
        
        super().__init__()
        self.game = game

        self.image = pygame.image.load("assets/perso_main/hit_box/head.png")

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = screen.get_width()//2 + self.width//2
        self.rect.y = screen.get_height()//2 + self.height//2
