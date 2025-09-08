import pygame

class boutton_jouer(pygame.sprite.Sprite):

    def __init__(self,screen):
        super().__init__()

        self.screen = screen

        self.image = pygame.image.load("assets/bg/boutton_jouer.png")
        self.rect = self.image.get_rect()

        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = self.screen.get_width()//2 - self.rect.width//2
        self.rect.y = self.screen.get_height()//2 - self.rect.height//2 + 150


import pygame

class ascension(pygame.sprite.Sprite):

    def __init__(self,screen):
        super().__init__()

        self.screen = screen

        self.image = pygame.image.load("assets/bg/ascension.png")
        self.rect = self.image.get_rect()

        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = self.screen.get_width()//2 - self.width//2
        self.rect.y = self.screen.get_height()//2 - self.height//2 - 200
        
        
