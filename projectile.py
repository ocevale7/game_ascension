import pygame

class bullet(pygame.sprite.Sprite):

    def __init__(self,game):
        
        super().__init__()
        
        self.velocity = 10
        self.game = game
        self.haveto_remove = False
        self.dommage = 10

        self.direction = game.player.direction
        
        self.image = pygame.image.load('assets/pop/projectile.png')
        self.rect = self.image.get_rect()

        self.rect.y = game.player.rect.y + (game.player.height // 2)
        
        if self.direction == 1:
            
            self.rect.x = game.player.rect.x + game.player.width
            
        elif self.direction == 2:
            
            self.rect.x = game.player.rect.x

        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]
        
        self.origin_image = self.image
        self.angle = 0

    def rotate(self):
        if self.direction == 1:
            self.angle += 30
        elif self.direction == 2:
            self.angle -= 30
        self.image = pygame.transform.rotozoom(self.origin_image,self.angle, 1)
        self.rect = self.image.get_rect(center = self.rect.center)

    def remove(self):
        self.game.all_projectiles.remove(self)
        self.game.all.remove(self)

    def move(self):

        if self.direction == 1:
            self.rect.x += self.velocity
        elif self.direction == 2:
            self.rect.x -= self.velocity
        self.rotate()

        if self.game.check_collision(self,self.game.all_blocs) or self.game.check_collision(self,self.game.all_monsters):
            for i in self.game.all_monsters:
                if self.game.check_collision_sprite(self,i):
                    i.pv -= self.dommage

            self.remove()

class bullet_tireur(pygame.sprite.Sprite):

    def __init__(self,game):
        
        super().__init__()
        
        self.velocity = 10
        self.game = game
        self.haveto_remove = False
        self.dommage = 25

        self.direction = game.tireur_direction
        
        self.image = pygame.image.load('assets/pop/projectile_tireur.png')
        self.rect = self.image.get_rect()

        self.rect.y = game.co["y"]
        self.rect.x = game.co["x"]

        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]
        
        self.origin_image = self.image
        self.angle = 0

    def rotate(self):
        if self.direction == 1:
            self.angle += 30
        elif self.direction == 2:
            self.angle -= 30
        self.image = pygame.transform.rotozoom(self.origin_image,self.angle, 1)
        self.rect = self.image.get_rect(center = self.rect.center)

    def remove(self):
        self.game.all_projectiles_tireurs.remove(self)
        self.game.all.remove(self)

    def move(self):

        if self.direction == 0:
            self.rect.x -= self.velocity
        elif self.direction == 1:
            self.rect.x += self.velocity
        elif self.direction == 2:
            self.rect.y -= self.velocity
        elif self.direction == 3:
            self.rect.y += self.velocity
            
        self.rotate()

        if self.game.check_collision(self,self.game.all_blocs):
            self.remove()
        if self.game.check_collision_sprite(self,self.game.player):
            self.game.player.pv -= self.dommage
            self.remove()

                
