import pygame
import random
pygame.init()

pygame.mixer.init()
WIDTH,HEIGHT = 800,800
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Space invaders")
#asset loading --- 1)pic  2)sound 

# 1)
bg_image = pygame.image.load("background.jpg").convert()
bg_image = pygame.transform.scale(bg_image,(800,800))
bullet_image = pygame.image.load("bullet.png").convert()
bullet_image = pygame.transform.scale(bullet_image,(30,30))
enemy_image= pygame.image.load("enemy.png").convert()
enemy_image= pygame.transform.scale(enemy_image,(30,30))
rocket_image = pygame.image.load("rocket.png").convert()
rocket_image = pygame.transform.scale(rocket_image,(30,30))
# 2)
bg_sound = pygame.mixer.Sound("bgmusic.wav")
shoot_sound =pygame.mixer.Sound("shoot.wav")
win_sound =pygame.mixer.Sound("win.wav")
lose_sound =pygame.mixer.Sound("Game_over.wav")

#bg music to play throughout the game

pygame.mixer.music.load("bgmusic.wav")
pygame.mixer.music.set_volume(0.6)
pygame.mixer.music.play(-1)#loop forever

#plyr init

player = pygame.Rect(370,700,30,30)
player_speed=5
bullets = []
enemies = []
bullet_speed = 10
enemy_speed = 4

#GAME STATE

score = 0
win_score = 100
game_over = False
win=False
font=pygame.font.SysFont("Arial",30)
big_font = pygame.font.SysFont("Arial",95)

#game func

# enemy init
SPAWN_EVENT = pygame.USEREVENT+1
pygame.time.set_timer(SPAWN_EVENT,800)
def spawn_enemy():
    x=random.randint(0,WIDTH-30)#40 enemy size
    enemies.append(pygame.Rect(x,0,30,30))
#reset func

def reset():
    global bullets,enemies,score,game_over,win,music
    bullets=[]
    enemies=[]
    game_over=False
    win=False
    music_stopped = False
    #starting pos
    player.x=370
    #restart bg music
    pygame.mixer.music.play(-1)
#draw func-add the sprites
def draw():
    screen.blit(bg_image,(0,0))
    screen.blit(rocket_image,player)
    for b in bullets:
        screen.blit(bullet_image,b)
    for e in enemies:
        screen.blit(enemy_image,e)
    score_text=font.render(f"Score:{score}",True,(255,255,255))
    screen.blit(score_text,(10,10))

    if game_over:
        text=big_font.render("Game Over",True,(0,255,0))
        screen.blit(text,(400,400))

    if win:
        text=big_font.render("You Win!",True,(0,255,0))
        screen.blit(text,(400,400))

    pygame.display.update()
#main func
running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == SPAWN_EVENT and not game_over and not win:
            spawn_enemy()
        if event.type==pygame.KEYDOWN:
            #shoot enemy
            if event.key == pygame.K_SPACE and not game_over and not win:
                bullets.append(pygame.Rect(player.x+25,player.y,10,20))
                shoot_sound.play()
            #reset game
            if event.key==pygame.K_z:
                reset()
            for b in bullets[:]:
                b.y-=bullet_speed

                if b.y<0:
                    bullets.remove(b)
            for e in enemies[:]:
                e.y+=enemy_speed
                if e.colliderect(player):
                    game_over=True
                if e.y>HEIGHT:
                    enemies.remove(e)
            #bullet collide
            for b in bullets[:]:
                for e in enemies[:]:                    
                    if b.colliderect(e):
                        if b in bullets:
                            bullets.remove(b)
                        if e in enemies:
                            enemies.remove(e)
                        score+=5
        if (game_over or win) and not music_stopped:
            pygame.mixer.music.stop()
            music_stopped=True
            if game_over:
                lose_sound.play()
            if win:
                win_sound.play()
    draw()
pygame.quit()