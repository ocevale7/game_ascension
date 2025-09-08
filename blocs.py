import pygame

class red_brique(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/red_brique.png").convert()

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class brown_brique(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/brown_brique.png").convert()

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class dirt(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game
        self.image = pygame.image.load("assets/blocs/dirt.png").convert()

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class minerai(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/minerai.png").convert()

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class grass(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/grass.png").convert()

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class noir(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/noir.png").convert()

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class feuille_verte(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/feuille_verte.png")
        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class buche_verte(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/buche_verte.png").convert()

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class feuille_rose(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/feuille_rose.png")
        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class buche_rose(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/buche_rose.png").convert()

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

class feuille_pin(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/feuille_pin.png")
        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
        
class buche_pin(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image = pygame.image.load("assets/blocs/buche_pin.png").convert()

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]
