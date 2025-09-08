import pygame

class bat_horiz(pygame.sprite.Sprite):

    def __init__(self,game):
        
        super().__init__()
        self.game = game

        self.velocity = 2
        self.pv = 30

        self.image_1 = pygame.image.load("assets/monsters/bat/bat_1.png")
        self.image_2 = pygame.image.load("assets/monsters/bat/bat_2.png")

        self.image = self.image_1

        self.rect = self.image.get_rect()

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

    def update_health_bar(self,surface):
            
        bar_color = (255,0,0)
        bar_position = [(self.rect.x+self.width//2)-self.pv//2,self.rect.y,self.pv,2]

        pygame.draw.rect(surface, bar_color, bar_position)

    def move(self,compteur,game):

        c = compteur // 10
        t = int(str(c)[-1])

        if t %2 == 0:
            self.image = self.image_1
        else:
            self.image = self.image_2
        
        compteur //= 200

        if compteur%2 == 0:
            self.rect.x += self.velocity
            if game.check_collision(self,game.all_blocs):
                self.rect.x -= self.velocity
        else:
            self.rect.x -= self.velocity
            if game.check_collision(self,game.all_blocs):
                self.rect.x += self.velocity

        if self.pv <= 0:
            self.remove()

    def remove(self):
        self.game.all_monsters.remove(self)
        self.game.all_bats.remove(self)

class bat_vert(pygame.sprite.Sprite):

    def __init__(self,game):
        
        super().__init__()
        self.game = game

        self.velocity = 2
        self.pv = 30

        self.image_1 = pygame.image.load("assets/monsters/bat/bat_1.png")
        self.image_2 = pygame.image.load("assets/monsters/bat/bat_2.png")

        self.image = self.image_1

        self.rect = self.image.get_rect()

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

    def update_health_bar(self,surface):
            
        bar_color = (255,0,0)
        bar_position = [(self.rect.x+self.width//2)-self.pv//2,self.rect.y,self.pv,2]

        pygame.draw.rect(surface, bar_color, bar_position)

    def move(self,compteur,game):

        c = compteur // 10
        t = int(str(c)[-1])

        if t %2 == 0:
            self.image = self.image_1
        else:
            self.image = self.image_2
        
        compteur //= 200

        if compteur%2 == 0:
            self.rect.y += self.velocity
            if game.check_collision(self,game.all_blocs):
                self.rect.y -= self.velocity
        else:
            self.rect.y -= self.velocity
            if game.check_collision(self,game.all_blocs):
                self.rect.y += self.velocity

        if self.pv <= 0:
            self.remove()

    def remove(self):
        self.game.all_monsters.remove(self)
        self.game.all_bats.remove(self)

class piranha_horiz(pygame.sprite.Sprite):

    def __init__(self,game):
        
        super().__init__()
        self.game = game

        self.direction = 1

        self.velocity = 2
        self.pv = 30

        self.image_left_1 = pygame.image.load("assets/monsters/piranha/piranha_left_1.png")
        self.image_left_2 = pygame.image.load("assets/monsters/piranha/piranha_left_2.png")
        self.image_right_1 = pygame.image.load("assets/monsters/piranha/piranha_right_1.png")
        self.image_right_2 = pygame.image.load("assets/monsters/piranha/piranha_right_2.png")

        self.image = self.image_right_1

        self.rect = self.image.get_rect()

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

    def update_health_bar(self,surface):
            
        bar_color = (255,0,0)
        bar_position = [(self.rect.x+self.width//2)-self.pv//2,self.rect.y,self.pv,2]

        pygame.draw.rect(surface, bar_color, bar_position)

    def move(self,compteur,game):

        c = compteur // 10
        t = int(str(c)[-1])

        if self.direction == 1:
            if t %2 == 0:
                self.image = self.image_right_1
            else:
                self.image = self.image_right_2
        else:
            if t %2 == 0:
                self.image = self.image_left_1
            else:
                self.image = self.image_left_2
        
        compteur //= 200

        if compteur%2 == 0:
            self.direction = 1
            self.rect.x += self.velocity
            if game.check_collision(self,game.all_blocs):
                self.rect.x -= self.velocity
        else:
            self.direction = 2
            self.rect.x -= self.velocity
            if game.check_collision(self,game.all_blocs):
                self.rect.x += self.velocity

        if self.pv <= 0:
            self.remove()

    def remove(self):
        self.game.all_monsters.remove(self)
        self.game.all_piranhas.remove(self)

class piranha_vert(pygame.sprite.Sprite):

    def __init__(self,game):
        
        super().__init__()
        self.game = game

        self.direction = 1

        self.velocity = 2
        self.pv = 30

        self.image_up_1 = pygame.image.load("assets/monsters/piranha/piranha_up_1.png")
        self.image_up_2 = pygame.image.load("assets/monsters/piranha/piranha_up_2.png")
        self.image_down_1 = pygame.image.load("assets/monsters/piranha/piranha_down_1.png")
        self.image_down_2 = pygame.image.load("assets/monsters/piranha/piranha_down_2.png")

        self.image = self.image_up_1

        self.rect = self.image.get_rect()

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

    def update_health_bar(self,surface):
            
        bar_color = (255,0,0)
        bar_position = [(self.rect.x+self.width//2)-self.pv//2,self.rect.y,self.pv,2]

        pygame.draw.rect(surface, bar_color, bar_position)

    def move(self,compteur,game):

        c = compteur // 10
        t = int(str(c)[-1])

        if self.direction == 2:
            if t %2 == 0:
                self.image = self.image_up_1
            else:
                self.image = self.image_up_2
        else:
            if t %2 == 0:
                self.image = self.image_down_1
            else:
                self.image = self.image_down_2
        
        compteur //= 200

        if compteur%2 == 0:
            self.direction = 1
            self.rect.y += self.velocity
            if game.check_collision(self,game.all_blocs):
                self.rect.y -= self.velocity
        else:
            self.direction = 2
            self.rect.y -= self.velocity
            if game.check_collision(self,game.all_blocs):
                self.rect.y += self.velocity

        if self.pv <= 0:
            self.remove()

    def remove(self):
        self.game.all_monsters.remove(self)
        self.game.all_piranhas.remove(self)

class tireur_left(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.pv = 20

        self.etape_1 = pygame.image.load("assets/monsters/tireur/tireur_left/etape_1.png")
        self.etape_2 = pygame.image.load("assets/monsters/tireur/tireur_left/etape_2.png")
        self.etape_3 = pygame.image.load("assets/monsters/tireur/tireur_left/etape_3.png")
        self.etape_4 = pygame.image.load("assets/monsters/tireur/tireur_left/etape_4.png")
        self.etape_5 = pygame.image.load("assets/monsters/tireur/tireur_left/etape_5.png")

        self.image = self.etape_1
        
        self.rect = self.image.get_rect()

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

    def move(self,time,game):
        time%=50
        if time < 10:
            self.image = self.etape_1
        elif time < 20:
            self.image = self.etape_2
        elif time < 30:
            self.image = self.etape_3
        elif time < 40:
            self.image = self.etape_4
        else:
            self.image = self.etape_5

        if time == 49:
            self.game.tireur_direction = 0
            self.game.co["x"] = self.rect.x - 5
            self.game.co["y"] = self.rect.y + self.height//2 - self.game.bullet_tireur.height//2
            self.game.lunch_projectile_tireur()

        if self.pv <= 0:
            self.remove()

    def update_health_bar(self,surface):
        
        bar_color = (255,0,0)
        bar_position = [(self.rect.x+self.width//2)-self.pv//2,self.rect.y-10,self.pv,2]

        pygame.draw.rect(surface, bar_color, bar_position)

    def remove(self):
        self.game.all_tireurs.remove(self)
        self.game.all_monsters.remove(self)

class tireur_right(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.pv = 20

        self.etape_1 = pygame.image.load("assets/monsters/tireur/tireur_right/etape_1.png")
        self.etape_2 = pygame.image.load("assets/monsters/tireur/tireur_right/etape_2.png")
        self.etape_3 = pygame.image.load("assets/monsters/tireur/tireur_right/etape_3.png")
        self.etape_4 = pygame.image.load("assets/monsters/tireur/tireur_right/etape_4.png")
        self.etape_5 = pygame.image.load("assets/monsters/tireur/tireur_right/etape_5.png")

        self.image = self.etape_1
        
        self.rect = self.image.get_rect()

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

    def move(self,time,game):
        time%=50
        if time < 10:
            self.image = self.etape_1
        elif time < 20:
            self.image = self.etape_2
        elif time < 30:
            self.image = self.etape_3
        elif time < 40:
            self.image = self.etape_4
        else:
            self.image = self.etape_5

        if time == 49:
            self.game.tireur_direction = 1
            self.game.co["x"] = self.rect.x + self.width + 5
            self.game.co["y"] = self.rect.y + self.height//2 - self.game.bullet_tireur.height//2
            self.game.lunch_projectile_tireur()

        if self.pv <= 0:
            self.remove()

    def update_health_bar(self,surface):
            
        bar_color = (255,0,0)
        bar_position = [(self.rect.x+self.width//2)-self.pv//2,self.rect.y-10,self.pv,2]

        pygame.draw.rect(surface, bar_color, bar_position)

    def remove(self):
        self.game.all_tireurs.remove(self)
        self.game.all_monsters.remove(self)

class tireur_top(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.pv = 20

        self.etape_1 = pygame.image.load("assets/monsters/tireur/tireur_top/etape_1.png")
        self.etape_2 = pygame.image.load("assets/monsters/tireur/tireur_top/etape_2.png")
        self.etape_3 = pygame.image.load("assets/monsters/tireur/tireur_top/etape_3.png")
        self.etape_4 = pygame.image.load("assets/monsters/tireur/tireur_top/etape_4.png")
        self.etape_5 = pygame.image.load("assets/monsters/tireur/tireur_top/etape_5.png")

        self.image = self.etape_1
        
        self.rect = self.image.get_rect()

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

    def move(self,time,game):
        time%=50
        if time < 10:
            self.image = self.etape_1
        elif time < 20:
            self.image = self.etape_2
        elif time < 30:
            self.image = self.etape_3
        elif time < 40:
            self.image = self.etape_4
        else:
            self.image = self.etape_5

        if time == 49:
            self.game.tireur_direction = 2
            self.game.co["x"] = self.rect.x + self.width//2 - self.game.bullet_tireur.width//2
            self.game.co["y"] = self.rect.y - 5
            self.game.lunch_projectile_tireur()

        if self.pv <= 0:
            self.remove()

    def update_health_bar(self,surface):
            
        bar_color = (255,0,0)
        bar_position = [(self.rect.x+self.width//2)-self.pv//2,self.rect.y-10,self.pv,2]

        pygame.draw.rect(surface, bar_color, bar_position)

    def remove(self):
        self.game.all_tireurs.remove(self)
        self.game.all_monsters.remove(self)

class tireur_down(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.pv = 20

        self.etape_1 = pygame.image.load("assets/monsters/tireur/tireur_down/etape_1.png")
        self.etape_2 = pygame.image.load("assets/monsters/tireur/tireur_down/etape_2.png")
        self.etape_3 = pygame.image.load("assets/monsters/tireur/tireur_down/etape_3.png")
        self.etape_4 = pygame.image.load("assets/monsters/tireur/tireur_down/etape_4.png")
        self.etape_5 = pygame.image.load("assets/monsters/tireur/tireur_down/etape_5.png")

        self.image = self.etape_1
        
        self.rect = self.image.get_rect()

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

    def move(self,time,game):
        time%=50
        if time < 10:
            self.image = self.etape_1
        elif time < 20:
            self.image = self.etape_2
        elif time < 30:
            self.image = self.etape_3
        elif time < 40:
            self.image = self.etape_4
        else:
            self.image = self.etape_5

        if time == 49:
            self.game.tireur_direction = 3
            self.game.co["x"] = self.rect.x + self.width // 2 - self.game.bullet_tireur.width//2
            self.game.co["y"] = self.rect.y + self.height + 5
            self.game.lunch_projectile_tireur()

        if self.pv <= 0:
            self.remove()

    def update_health_bar(self,surface):
            
        bar_color = (255,0,0)
        bar_position = [(self.rect.x+self.width//2)-self.pv//2,self.rect.y-10,self.pv,2]

        pygame.draw.rect(surface, bar_color, bar_position)

    def remove(self):
        self.game.all_tireurs.remove(self)
        self.game.all_monsters.remove(self)

class zombie(pygame.sprite.Sprite):

    def __init__(self,game):
        
        super().__init__()
        self.game = game

        self.velocity = 2
        self.pv = 50

        self.image_zombie_left_1 = pygame.image.load("assets/monsters/zombie/zombie_left_1.png")
        self.image_zombie_right_1= pygame.image.load("assets/monsters/zombie/zombie_right_1.png")
        self.image_zombie_left_2 = pygame.image.load("assets/monsters/zombie/zombie_left_2.png")
        self.image_zombie_right_2= pygame.image.load("assets/monsters/zombie/zombie_right_2.png")

        self.image = self.image_zombie_left_1

        self.rect = self.image.get_rect()

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

    def update_health_bar(self,surface):

        if self.pv <= 0:
            self.remove()
            
        bar_color = (255,0,0)
        bar_position = [((self.rect.x+self.width//2)-self.pv//2),self.rect.y-10,self.pv,2]

        pygame.draw.rect(surface, bar_color, bar_position)

    def move(self,compteur,game):

        skin = compteur // 10
        compteur //= 200

        if not(self.game.check_collision(self,self.game.all_blocs)):
            self.rect.y += self.game.gravity
        if compteur % 2 == 0:
            self.rect.x += self.velocity
            if skin % 2 == 0:
                self.image = self.image_zombie_right_1
            else:
                self.image = self.image_zombie_right_2
        else:
            self.rect.x -= self.velocity
            if skin % 2 == 0:
                self.image = self.image_zombie_left_1
            else:
                self.image = self.image_zombie_left_2
        

    def remove(self):
        self.game.all_monsters.remove(self)
        self.game.all_zombies.remove(self)
        self.game.all.remove(self)
        
