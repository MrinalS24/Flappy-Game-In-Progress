import pygame

pygame.init()

WIDTH = 864
HEIGHT = 768

screen = pygame.display.set_mode((WIDTH, HEIGHT))

bg = pygame.image.load("images/background.png")
ground = pygame.image.load("images/road.png")

ground_x = 0
scroll_speed = 3
flying = False
game_over = False
pipe_gap = 150
pipe_frequency = 1500
last_pipe = pygame.time.get_ticks() - pipe_frequency

clock = pygame.time.Clock()
fps = 60

class Bird(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        img_1 = pygame.image.load("images/flappy_down.png")
        img_2 = pygame.image.load("images/flappy_bird.png")
        img_3 = pygame.image.load("images/flappy_up.png")
        self.images = [img_1, img_2, img_3]
        self.index = 0
        self.wait_counter = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]
        self.velocity = 0
        self.clicked = False
    
    def update(self):
        if game_over == False:
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                self.velocity = -7
            
            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False
            if flying == True:
                self.wait_counter += 1
                if self.wait_counter > 5:
                    self.wait_counter = 0
                    self.index += 1
                    if self.index >= len(self.images):
                        self.index = 0
                
            self.image = self.images[self.index]
            self.image = pygame.transform.rotate(self.images[self.index], self.velocity * -2)
        
        else:
            self.image = pygame.transform.rotate(self.images[self.index], -180)
        
        if flying == True:
            self.velocity += 0.5
            if self.velocity > 8:
                self.velocity = 8
            if self.rect.bottom < 650:
                self.rect.y += int(self.velocity)


class Pipes(pygame.sprite.Sprite):
    def __init__(self, x, y, pos):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("images/bar.png")
        self.rect = self.image.get_rect()
        if pos == 1:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x,y - int(pipe_gap/2)]
        
        elif pos == -1:
            self.rect.topleft = [x,y + int(pipe_gap/2)]
    
    def update(self):
        self.rect.x += scroll_speed
        if self.rect.right < 0:
            self.kill()
        
        

flappy_bird = Bird(100, 309)
bird_group = pygame.sprite.Group()
bird_group.add(flappy_bird)

pipe_group = pygame.sprite.Group()





while True:
    clock.tick(fps)

    screen.blit(bg, (0,0))
    screen.blit(ground, (ground_x,650))

    if flying == True and game_over == False:
        #Setting a rotating ground
        ground_x -= scroll_speed
        if abs(ground_x) > 35:
            ground_x = 0
        
        current_time = pygame.time.get_ticks()
        if current_time - last_pipe > pipe_frequency:
            pass
    
    #Display the Bird
    bird_group.draw(screen)
    bird_group.update()

    if flappy_bird.rect.bottom >= 650:
        game_over = True
        flying = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        
        if event.type == pygame.MOUSEBUTTONDOWN and flying == False and game_over == False:
            flying = True

    pygame.display.update()

