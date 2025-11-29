import pygame

pygame.init()

WIDTH = 864
HEIGHT = 768

screen = pygame.display.set_mode((WIDTH, HEIGHT))

bg = pygame.image.load("images/background.png")
ground = pygame.image.load("images/road.png")

ground_x = 0
scroll_speed = 3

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
    
    def update(self):
        self.wait_counter += 1
        if self.wait_counter > 5:
            self.wait_counter = 0
            self.index += 1
            if self.index >= len(self.images):
                self.index = 0
        
        self.image = self.images[self.index]

flappy_bird = Bird(100, 309)
bird_group = pygame.sprite.Group()
bird_group.add(flappy_bird)





while True:
    clock.tick(fps)

    screen.blit(bg, (0,0))

    #Setting a rotating ground
    screen.blit(ground, (ground_x,650))
    ground_x -= scroll_speed
    if abs(ground_x) > 35:
        ground_x = 0
    
    #Display the Bird
    bird_group.draw(screen)
    bird_group.update()


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    pygame.display.update()
