import pygame
import random
import time

pygame.init()
font = pygame.font.Font(None,40)
WIDTH = 850
HEIGHT = 650
score = 0
screen = pygame.display.set_mode((WIDTH,HEIGHT))
ground = pygame.image.load("C:\\Users\\sgarg\\OneDrive\\Desktop\\Python pro game develpoer\\flappy\\ground.png")
Background = pygame.image.load("C:\\Users\\sgarg\\OneDrive\\Desktop\\Python pro game develpoer\\flappy\\background flappy.png")
ground_scroll = 0
scroll_speed = 1
Flying = False
Gameover = False
#groups 
Pipegroup = pygame.sprite.Group()
birdgroup = pygame.sprite.Group()
Pipefrequency= 1575
lastpipe = pygame.time.get_ticks() - Pipefrequency
passpipe = False


button_image = pygame.image.load("C:\\Users\\sgarg\\OneDrive\\Desktop\\Python pro game develpoer\\flappy\\restart.png")
class Button():
    def __init__ (self,x,y,image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
    def draw(self):
        action = False
        screen.blit(self.image,(self.rect.x,self.rect.y))
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1:
                action = True
        return action


class Pipe(pygame.sprite.Sprite):
    def __init__(self,x,y,pos):
        pygame.sprite.Sprite.__init__(self)
        self.image =pygame.image.load("C:\\Users\\sgarg\\OneDrive\\Desktop\\Python pro game develpoer\\flappy\\pipe.png")
        self.rect=self.image.get_rect()
        #1 would be top pipe and -1 would be bottom pipe
        if pos == 1:
            self.image=pygame.transform.flip(self.image,False,True)
            self.rect.bottomleft = [x,y]
        elif pos == -1:
            self.rect.topleft = [x,y]

    def update(self):
        self.rect.x -= scroll_speed
class Bird(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.flappy = []
        self.index = 0
        self.count = 0
        for i in range (1,4):
            self.flappy1 = pygame.image.load(f"C:\\Users\\sgarg\\OneDrive\\Desktop\\Python pro game develpoer\\flappy\\Flappy {i}.png")
            self.flappy.append(self.flappy1)
        self.image = self.flappy[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]
        self.click = False
        self.velocity = 0
    def update(self):
        if Flying == True:
            self.velocity += 0.1 
            if self.velocity > 20:
                self.velocity = 0.5
            if self.rect.bottom < 500:
                self.rect.y += self.velocity
        if Gameover == False:
            if pygame.mouse.get_pressed()[0] == 1 and self.click == False:
                self.click = True
                self.velocity -= 5
            if pygame.mouse.get_pressed()[0] == 0:
                self.click = False
            flap_cool_down = 5
            self.count += 1
            if self.count > flap_cool_down:
                self.count = 0
                self.index += 1
                print(len(self.flappy))
                if self.index >= len(self.flappy):
                    self.index = 0
                self.image = self.flappy[self.index]
                self.image = pygame.transform.rotate(self.flappy[self.index],self.velocity*-5)
        else:
            self.image = pygame.transform.rotate(self.flappy[self.index],90)
           
def reset_game():
    global score
    Flappybird.rect.x = 100
    Flappybird.rect.y = HEIGHT//2
    Pipegroup.empty()
    score = 0



#creating object bird
Flappybird = Bird(100,HEIGHT//2)
birdgroup.add(Flappybird)

restart = Button(WIDTH/2,HEIGHT/2,button_image)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEBUTTONDOWN and Flying == False and Gameover == False:
            Flying = True
        


    #need to do it outside of for loop 
    screen.blit(Background,(0,-100))
    Pipegroup.draw(screen)
    screen.blit(ground,(ground_scroll,500))
    Ftype = font.render(str(score),True,"white")
    screen.blit(Ftype,(WIDTH/2,50))

    birdgroup.draw(screen)
    birdgroup.update()


        

    if not Gameover and Flying:
        timenow = pygame.time.get_ticks()
        if timenow - lastpipe > Pipefrequency:
    
        
            
            Pipe_H=random.randint(-100,100)
            bottom_p = Pipe(WIDTH,(HEIGHT/2)+Pipe_H,-1)
            top_p = Pipe(WIDTH,(HEIGHT/2)+Pipe_H-150,1)

    

            Pipegroup.add(bottom_p)
            Pipegroup.add(top_p)
            lastpipe = timenow
      
        Pipegroup.update()
        ground_scroll -= scroll_speed
    if pygame.sprite.groupcollide(birdgroup,Pipegroup,False,False):
        Gameover = True
        Flying = False
        Flappybird.rect.y -= 0
        
        
    if Flappybird.rect.bottom > 500:
        Gameover =  True
        Flying = False

    if Gameover == True:
        if restart.draw():
            Gameover = False
            reset_game()

    if len(Pipegroup) > 0 :
        if birdgroup.sprites()[0].rect.left > Pipegroup.sprites()[0].rect.right and passpipe == False:
            score += 1
            passpipe = True






#restting the ground
    if ground_scroll < -50 :
        ground_scroll = 0
    pygame.display.update()