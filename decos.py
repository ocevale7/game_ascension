import pygame

class herbe(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/decors/herbe.png")
        
        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class herbe_fleurs(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/decors/herbe_fleurs.png")
        
        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class water(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/decors/water.png")
        
        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class dalle_water(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/decors/dalle_water.png")
        
        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
