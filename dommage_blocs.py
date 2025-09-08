import pygame

class spike_top(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image_1 = pygame.image.load("assets/dommage_blocs/spikes/spike_top_1.png")
        self.image_2 = pygame.image.load("assets/dommage_blocs/spikes/spike_top_2.png")

        self.image = self.image_1

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

    def move(self,time):
        time%=20
        if time < 10:
            self.image = self.image_1
        else:
            self.image = self.image_2

class spike_down(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image_1 = pygame.image.load("assets/dommage_blocs/spikes/spike_down_1.png")
        self.image_2 = pygame.image.load("assets/dommage_blocs/spikes/spike_down_2.png")

        self.image = self.image_1

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

    def move(self,time):
        time%=20
        if time < 10:
            self.image = self.image_1
        else:
            self.image = self.image_2

class spike_right(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image_1 = pygame.image.load("assets/dommage_blocs/spikes/spike_right_1.png")
        self.image_2 = pygame.image.load("assets/dommage_blocs/spikes/spike_right_2.png")

        self.image = self.image_1

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

    def move(self,time):
        time%=20
        if time < 10:
            self.image = self.image_1
        else:
            self.image = self.image_2

class spike_left(pygame.sprite.Sprite):

    def __init__(self,game):

        super().__init__()

        self.game = game

        self.image_1 = pygame.image.load("assets/dommage_blocs/spikes/spike_left_1.png")
        self.image_2 = pygame.image.load("assets/dommage_blocs/spikes/spike_left_2.png")

        self.image = self.image_1

        self.rect = self.image.get_rect()
        
        self.width = self.image.get_rect()[2]
        self.height = self.image.get_rect()[3]

        self.rect.x = game.co["x"]
        self.rect.y = game.co["y"]

    def move(self,time):
        time%=20
        if time < 10:
            self.image = self.image_1
        else:
            self.image = self.image_2


        
