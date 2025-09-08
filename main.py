import pygame
from game import *
from bg import *
import tkinter

pygame.init()
root = tkinter.Tk()

ecran_x = root.winfo_screenwidth()
ecran_y = root.winfo_screenheight()

pygame.display.set_caption("Ascension")
screen = pygame.display.set_mode((ecran_x,ecran_y),pygame.FULLSCREEN)

x = 0
y = 0

running = True

bg_attente = pygame.Surface((ecran_x,ecran_y))
world = 0

bg = pygame.Surface((5000,4000))

bg.fill((255,255,255))

font_hp = pygame.font.Font(None,50)

font_explication = pygame.font.Font(None,25)

game = Game(screen)

game.build

boutton_jouer = boutton_jouer(screen)
ascension = ascension(screen)

#Jump
temps_saut = 0
saut = False
compte_saut = 0

do_jump = False

#Marche
temps = 0
walk_right = False
walk_left = False

#Tire

temps_tire = 0

#Eau

first_time_water = False

#Etoile
n_etoiles = 0
mini_etoile = pygame.image.load("assets/spe/mini_star.png")

#Texte

explication_ligne_1 = font_explication.render("Bonjour voyageur ! Te voila dans le donjon d'Ascension !",1,(0,0,0))
explication_ligne_2 = font_explication.render("Je serai ton guide dans ce dangereux périple. Pour cela la première étape est d'apprendre à te déplacer !",1,(0,0,0))
explication_ligne_3 = font_explication.render("Utilise les touches 'q' et 'd' pour te déplacer de gauche à droite !",1,(0,0,0))
explication_ligne_4 = font_explication.render("Tu peux aussi sauter! Pour cela, maintien la touche espace. Une bare de chargement apparetera à coté de toi.",1,(0,0,0))
explication_ligne_5 = font_explication.render("Plus la bare sera grosse, plus tu sauteras haut! (Bien sur tu es quand meme limité à un saut max)",1,(0,0,0))

explication_ligne_6 = font_explication.render("Maintenant que tu sais te déplacer, il faut que je te prévienne d'un légé... quelque chose.",1,(0,0,0))
explication_ligne_7 = font_explication.render("Comme tu peux le voir en bas à gauche de ton écran, tu as une bare de vie.",1,(0,0,0))
explication_ligne_8 = font_explication.render("Tu vas donc devoir affronter quelques dangers. Ceux ci sont divers : des simples épines, aux affreux monstres.",1,(0,0,0))
explication_ligne_9 = font_explication.render("Pour te défendre, tu peux tirer une boule d'énergie avec clic gauche.",1,(0,0,0))

explication_ligne_10 = font_explication.render("Maintenant, parlons de ton objectif !",1,(0,0,0))
explication_ligne_11 = font_explication.render("Celui ci est simple : sortir.",1,(0,0,0))
explication_ligne_12 = font_explication.render("Pour cela il te faudra 2 choses, la première c'est trouver les 5 étoiles comme celle que tu vois juste ici.",1,(0,0,0))
explication_ligne_13 = font_explication.render("C'est ta première, je te l'offre. Pour la prendre, il faut te mettre de face, en appuyant sur 'z'.",1,(0,0,0))
explication_ligne_14 = font_explication.render("La seconde chose c'est trouver la sortie ! Tout simplement...",1,(0,0,0))
explication_ligne_15 = font_explication.render("Sur ce... Bonne chance...",1,(0,0,0))

explication_ligne_16 = font_explication.render("Te voila laché !",1,(0,0,0))
explication_ligne_17 = font_explication.render("Au faite, si tu meurs...",1,(0,0,0))
explication_ligne_18 = font_explication.render("Tu dois tout recommencer.",1,(0,0,0))

explication_ligne_19 = font_explication.render("Comme pour l'étoile, si tu veux le consommer, met toi de face.",1,(0,0,0))

while running:

    if world == 0:

        screen.blit(bg_attente,(0,0))
        screen.blit(boutton_jouer.image,(boutton_jouer.rect.x,boutton_jouer.rect.y))
        screen.blit(ascension.image,(ascension.rect.x,ascension.rect.y))
        
    elif world == 1:
        temps += 1
        screen.blit(bg,(x,y))

        screen.blit(explication_ligne_1,(x+120,y+280))
        screen.blit(explication_ligne_2,(x+120,y+320))
        screen.blit(explication_ligne_3,(x+120,y+360))
        screen.blit(explication_ligne_4,(x+120,y+400))
        screen.blit(explication_ligne_5,(x+120,y+440))

        screen.blit(explication_ligne_6,(x+120,y+1000))
        screen.blit(explication_ligne_7,(x+120,y+1040))
        screen.blit(explication_ligne_8,(x+120,y+1080))
        screen.blit(explication_ligne_9,(x+120,y+1120))

        screen.blit(explication_ligne_10,(x+120,y+1400))
        screen.blit(explication_ligne_11,(x+120,y+1440))
        screen.blit(explication_ligne_12,(x+120,y+1480))
        screen.blit(explication_ligne_13,(x+120,y+1520))
        screen.blit(explication_ligne_14,(x+120,y+1560))
        screen.blit(explication_ligne_15,(x+120,y+1600))

        screen.blit(explication_ligne_16,(x+52,y+3640))
        screen.blit(explication_ligne_17,(x+52,y+3680))
        screen.blit(explication_ligne_18,(x+52,y+3720))

        screen.blit(explication_ligne_19,(x+1400,y+3140))

        for i in game.all_projectiles:
            i.move()
            dedans = False
            for sprite in game.all:
                if i == sprite:
                    dedans = True

            if not(dedans):
                game.all.add(i)
        for i in game.all_projectiles_tireurs:
            i.move()
            dedans = False
            for sprite in game.all:
                if i == sprite:
                    dedans = True

            if not(dedans):
                game.all.add(i)

        for i in game.all_heal:
            i.soigne()

        for i in game.all_dommage_blocs:
            i.move(temps)

        for i in game.all_monsters:
            i.move(temps,game)
            i.update_health_bar(screen)

        if game.check_collision(game.player,game.all_water):
            game.gravity = game.gravity_water
            game.player.jump_velocity = game.player.jump_velocity_water
            game.player.velocity = game.player.velocity_water
        else:
            game.gravity = game.gravity_norm
            game.player.jump_velocity = game.player.jump_velocity_norm
            game.player.velocity = game.player.velocity_norm

        if game.check_collision(game.hit_box_head_player,game.all_water):
            if first_time_water:
                game.player.temps_water += 1
            else:
                first_time_water = True
                
            if game.player.temps_water >= 300:
                game.player.temps_water = 300
            game.player.update_water_bar(screen,game.player.temps_water)

        else:
            first_time_water = False
            game.player.temps_water = 0

        game.all_projectiles_tireurs.draw(screen)
        game.all_projectiles.draw(screen)
        game.all_blocs.draw(screen)
        game.all_monsters.draw(screen)
        game.all_heal.draw(screen)
        game.all_dommage_blocs.draw(screen)
        
        screen.blit(game.player.image,game.player.rect)

        game.hit_box_head_player.rect.x = game.player.rect.x
        game.hit_box_head_player.rect.y = game.player.rect.y

        screen.blit(game.hit_box_head_player.image,game.hit_box_head_player.rect)

        game.all_decos.draw(screen)

        bout_x_l = (x > 0) 
        bout_x_r = (x + -screen.get_width() < -bg.get_width())

        bout_y_t = (y > 0)
        bout_y_f = (y + -screen.get_height() < - bg.get_height())
        
        if game.pressed.get(pygame.K_d):

            walk_right = True

            if not(bout_x_r) and not(bout_x_l):
                x -= game.player.velocity
                for i in game.all:
                    i.rect.x -= game.player.velocity

                if game.check_collision(game.player,game.all_blocs):
                    x += game.player.velocity
                    for i in game.all:
                        i.rect.x += game.player.velocity

                    x -= 1
                    for i in game.all:
                        i.rect.x -= 1
                        
                    if game.check_collision(game.player,game.all_blocs):
                        x += 1
                        for i in game.all:
                            i.rect.x += 1

            else :

                if game.player.rect.x < screen.get_width()-game.player.width :
                    game.player.rect.x += game.player.velocity
                    if game.check_collision(game.player,game.all_blocs):
                        game.player.rect.x -= game.player.velocity

                        game.player.rect.x += 1
                        if game.check_collision(game.player,game.all_blocs):
                            game.player.rect.x -= 1

                if game.player.rect.x == (screen.get_width()//2) + game.player.width// 2:
                    x -= game.player.velocity
                    for i in game.all:
                        i.rect.x -= game.player.velocity

                    if game.check_collision(game.player,game.all_blocs):
                        x += game.player.velocity
                        for i in game.all:
                            i.rect.x += game.player.velocityy

                        x -= 1
                        for i in game.all:
                            i.rect.x -= 1
                            
                        if game.check_collision(game.player,game.all_blocs):
                            x += 1
                            for i in game.all:
                                i.rect.x += 1
        else:
            walk_right = False

        if game.pressed.get(pygame.K_a):
            walk_left = True
            
            if not(bout_x_l) and not(bout_x_r):
                x += game.player.velocity
                for i in game.all:
                    i.rect.x += game.player.velocity

                if game.check_collision(game.player,game.all_blocs):
                    x -= game.player.velocity
                    for i in game.all:
                        i.rect.x -= game.player.velocity

                    x += 1
                    for i in game.all:
                        i.rect.x += 1
                        
                    if game.check_collision(game.player,game.all_blocs):
                        x -= 1
                        for i in game.all:
                            i.rect.x -= 1
            else :

                if game.player.rect.x > 0 :
                    game.player.rect.x -= game.player.velocity
                    if game.check_collision(game.player,game.all_blocs):
                        game.player.rect.x += game.player.velocity

                        game.player.rect.x -= 1
                        if game.check_collision(game.player,game.all_blocs):
                            game.player.rect.x += 1

                if game.player.rect.x == (screen.get_width()//2) + game.player.width// 2:
                    x += game.player.velocity
                    for i in game.all:
                        i.rect.x += game.player.velocity

                    if game.check_collision(game.player,game.all_blocs):
                        x -= game.player.velocity
                        for i in game.all:
                            i.rect.x -= game.player.velocity

                        x += 1
                        for i in game.all:
                            i.rect.x += 1
                            
                        if game.check_collision(game.player,game.all_blocs):
                            x -= 1
                            for i in game.all:
                                i.rect.x -= 1

        else:
            walk_left = False

        if game.pressed.get(pygame.K_w):
            game.player.direction = 0

        game.player.walk(temps,walk_right,walk_left)

        if not(bout_y_t) and not(bout_y_f):
            y -= game.gravity
            for i in game.all:
                i.rect.y -= game.gravity

            do_jump = False

            if game.check_collision(game.player,game.all_blocs):
                y += game.gravity
                for i in game.all:
                    i.rect.y += game.gravity

                y -= 1
                for i in game.all:
                    i.rect.y -= 1
                    
                if game.check_collision(game.player,game.all_blocs):
                    y += 1
                    for i in game.all:
                        i.rect.y += 1
                        
                    do_jump = True
                else:
                    game.player.fall()

            else:
                game.player.fall()

        else:

            if game.player.rect.y < screen.get_height()-game.player.height:
                game.player.rect.y += game.gravity
                do_jump = False
                if game.check_collision(game.player,game.all_blocs):
                    game.player.rect.y -= game.gravity
                    
                    game.player.rect.y += 1
                    if game.check_collision(game.player,game.all_blocs):
                        game.player.rect.y -= 1
                        
                    else:
                        game.player.fall()
                    do_jump = True

                else:
                    game.player.fall()

            if game.player.rect.y == (screen.get_height()//2) + game.player.height// 2:
                y -= game.gravity
                for i in game.all:
                    i.rect.y -= game.gravity

                do_jump = False

                if game.check_collision(game.player,game.all_blocs):
                    y += game.gravity
                    for i in game.all:
                        i.rect.y -= game.gravity

                    y -= 1
                    for i in game.all:
                        i.rect.y -= 1

                    if game.check_collision(game.player,game.all_blocs):
                        y +=1
                        for i in game.all:
                            i.rect.y += 1
                            
                        do_jump = True
                    else:
                        game.player.fall()
                    
                else:
                    game.player.fall()

        if (game.pressed.get(pygame.K_SPACE) and do_jump):

            game.player.prepare_jump()
            
            temps_saut += 1
            saut = True
            compte_saut = 0

            if temps_saut > 100:
                temps_saut = 100
                

            game.player.bar_charge_saut(screen,temps_saut)

        if saut and not(game.pressed.get(pygame.K_SPACE)):
            compte_saut += 1

            game.player.jump()

            if not(bout_y_t) and not(bout_y_f):
                y += game.player.jump_velocity
                for i in game.all:
                    i.rect.y += game.player.jump_velocity

                if game.check_collision(game.player,game.all_blocs):
                    y -= game.player.jump_velocity
                    for i in game.all:
                        i.rect.y -= game.player.jump_velocity
                        
                    compte_saut = temps_saut

            else:

                if game.player.rect.y > 0 :
                    game.player.rect.y -= game.player.jump_velocity
                    if game.check_collision(game.player,game.all_blocs):
                        game.player.rect.y += game.player.jump_velocity

                        compte_saut = temps_saut

                if game.player.rect.y == (screen.get_height()//2) + game.player.height// 2:
                    y += game.player.jump_velocity
                    for i in game.all:
                        i.rect.y += game.player.jump_velocity

                    if game.check_collision(game.player,game.all_blocs):
                        y -= game.player.jump_velocity
                        for i in game.all:
                            i.rect.y -= game.player.jump_velocity
                                
                        compte_saut = temps_saut

            if temps_saut == compte_saut:
                saut = False
                temps_saut = 0

        if game.player.direction != 0 and not(walk_right) and not(walk_left) and do_jump and game.pressed.get("click"):
            temps_tire += 1

            game.player.prepare_tire(temps_tire)

            if temps_tire == 50:

                temps_tire = 0
                game.lunch_projectile()
                pygame.time.wait(10)
        else:
            temps_tire = 0

        if game.player.pv <= 0:
            game = Game(screen)
            x,y = 0,0
            game.player.rect.x,game.player.rect.y = screen.get_width()//2 + game.player.width//2,screen.get_height()//2 + game.player.height//2

        #Vie
        game.player.update_health_bar(screen,temps)
        
        texte_hp = "HP : %d"%(game.player.pv)
        hp_player = font_hp.render(texte_hp,1,(0,0,0))

        screen.blit(hp_player,(40,screen.get_height()-65))

        #Stars
        
        for i in game.all_stars:
            if game.check_collision_sprite(game.player,i) and game.player.direction == 0:
                n_etoiles += 1
                i.remove()
        texte_etoile = "x "+str(n_etoiles)
        
        screen.blit(mini_etoile,(screen.get_width()-150,screen.get_height()-65))
        show_etoiles = font_hp.render(texte_etoile,1,(0,0,0))

        screen.blit(show_etoiles,(screen.get_width()-80,screen.get_height()-50))
        
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False
                pygame.quit()

            game.pressed[event.key] = True

        elif event.type == pygame.KEYUP:

            game.pressed[event.key] = False

        elif event.type == pygame.MOUSEBUTTONDOWN:

            game.pressed["click"] = True

            if world == 0:

                pos_souris = pygame.mouse.get_pos()

                if  boutton_jouer.rect.x < pos_souris[0] < boutton_jouer.rect.x + boutton_jouer.width and boutton_jouer.rect.y < pos_souris[1] < boutton_jouer.rect.y + boutton_jouer.height:
                    world = 1

        elif event.type == pygame.MOUSEBUTTONUP:

            game.pressed["click"] = False
