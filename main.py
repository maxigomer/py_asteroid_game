import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import *
from shot import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    group_drawable = pygame.sprite.Group()
    group_updateable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (group_drawable,group_updateable)
    Asteroid.containers = (asteroids,group_drawable,group_updateable)
    AsteroidField.containers = (group_updateable)
    Shot.containers = (shots,group_drawable,group_updateable)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        group_updateable.update(dt)

        screen.fill("black")

        for ast in asteroids:
            if ast.check_collision(player):
                print("Game over!")
                sys.exit()
            for shot in shots:
                if ast.check_collision(shot):
                    ast.split()
                    shot.kill()
        for obj in group_drawable:
            obj.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
