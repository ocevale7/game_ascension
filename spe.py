import pygame

class star(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/spe/star.png")

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

    def remove(self):
        self.game.all_stars.remove(self)
        self.game.all_decos.remove(self)
