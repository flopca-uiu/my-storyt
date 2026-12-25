import pygame
import random


class Sprite(pygame.sprite.Sprite):
    def __init__(self, x, y, image_path, speed, target_size=None):
        super().__init__()
        try:
            self.image = pygame.image.load(image_path).convert_alpha()
            if target_size:
                self.image = pygame.transform.scale(self.image, target_size)
        except:
            if target_size:
                self.image = pygame.Surface(target_size)
            else:
                self.image = pygame.Surface((30, 30))
            self.image.fill((255, 255, 255))
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def update(self):
        self.rect.y += self.speed


class Player(Sprite):
    def __init__(self, x, y, image_path, speed, size):
        super().__init__(x, y, image_path, speed, size)

    def update(self):
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT]:
            self.rect.x -= 6
        if keys[pygame.K_RIGHT]:
            self.rect.x += 6
        
        
        if self.rect.left < 0: self.rect.left = 0
        if self.rect.right > 1000: self.rect.right = 1000

def main():
    pygame.init()
    pygame.mixer.init()
    
    
    WIDTH = 1000
    HEIGHT = 700
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Space Shooter Pro")
    clock = pygame.time.Clock()

    all_sprites = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    bullets = pygame.sprite.Group()

    
    
    
    player = Player(WIDTH//2, HEIGHT-100, 'rocket.png', 0, (80, 80))
    all_sprites.add(player)

    
    try:
        background = pygame.image.load('galaxy.jpg').convert()
        background = pygame.transform.scale(background, (WIDTH, HEIGHT))
    except:
        background = pygame.Surface((WIDTH, HEIGHT))
        background.fill((0, 0, 20))

    
    try:
        pygame.mixer.music.load('space.ogg')
        pygame.mixer.music.play(-1)
    except:
        print("Файл space.ogg не найден")

    
    try:
        shoot_sound = pygame.mixer.Sound('fire.ogg')
    except:
        shoot_sound = None
        print("Файл fire.ogg не найден")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    
                    bullet = Sprite(player.rect.centerx - 10, player.rect.top, 'bullet.png', -7, (20, 40))
                    all_sprites.add(bullet)
                    bullets.add(bullet)
                    if shoot_sound:
                        shoot_sound.play()

        if random.randint(1, 40) == 1:
            enemy = Sprite(random.randint(0, WIDTH-60), -60, 'ufo.png', 2, (60, 60))
            all_sprites.add(enemy)
            enemies.add(enemy)

        all_sprites.update()

        pygame.sprite.groupcollide(bullets, enemies, True, True)
        if pygame.sprite.spritecollide(player, enemies, False):
            print("Game Over!")
            running = False

        for s in bullets:
            if s.rect.bottom < 0 or s.rect.top > HEIGHT:
                s.kill()
        for s in enemies:
            if s.rect.bottom < 0 or s.rect.top > HEIGHT:
                s.kill()

        screen.blit(background, (0, 0))
        all_sprites.draw(screen)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main( )