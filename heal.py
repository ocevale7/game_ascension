import pygame

class medkit(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/heal/medkit.png")

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

    def soigne(self):
        if self.game.check_collision_sprite(self,self.game.player) and self.game.player.pv != 100 and self.game.player.direction == 0:
            self.game.player.pv = (0*self.game.player.pv)+100
            self.remove()

    def remove(self):
        self.game.all_heal.remove(self)


class bandage(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/heal/bandage.png")

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

    def soigne(self):
        if self.game.check_collision_sprite(self,self.game.player) and self.game.player.pv < 75 and self.game.player.direction == 0:
            if self.game.player.pv <= 60:
                self.game.player.pv += 15
            else:
                self.game.player.pv += 15-(self.game.player.pv-60)

            self.remove()

    def remove(self):
        self.game.all_heal.remove(self)
