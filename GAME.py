import pygame
import random
pygame.init()

pygame.mixer.init()
WIDTH,HEIGHT = 800,800
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Space invaders")
#asset loading
bg_image = pygame.image.load("background.jpg").convert()
bg_image = pygame.transform.scale(bg_image,(800,800))
bullet_image = pygame.image.load("bullet.png").convert()
bullet_image = pygame.transform.scale(bullet_image,(30,30))
enemy_image= pygame.image.load("enemy.png").convert()
enemy_image= pygame.transform.scale(enemy_image,(30,30))
rocket_image = pygame.image.load("rocket.png").convert()
rocket_image = pygame.transform.scale(rocket_image,(30,30))

bg_sound = pygame.mixer.Sound("bgmusic.wav")
shoot_sound =pygame.mixer.Sound("shoot.wav")
win_sound =pygame.mixer.Sound("win.wav")
lose_sound =pygame.mixer.Sound("Game_over.wav")
