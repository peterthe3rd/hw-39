import pygame
import random

WIDTH, HEIGHT = 640, 360
COLOR_CHANGE = pygame.USEREVENT + 1

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Two sprites")

s1 = pygame.Surface((120, 120)); s1.fill((200, 50, 50))
s2 = pygame.Surface((120, 120)); s2.fill((50, 50, 200))
r1 = s1.get_rect(center=(WIDTH * 0.33, HEIGHT // 2))
r2 = s2.get_rect(center=(WIDTH * 0.66, HEIGHT // 2))

pygame.time.set_timer(COLOR_CHANGE, 1000)

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        if e.type == COLOR_CHANGE or (e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE):
            tgt = s1 if random.choice((True, False)) else s2
            tgt.fill((random.randint(30,255), random.randint(30,255), random.randint(30,255)))

    screen.fill((30, 30, 30))
    screen.blit(s1, r1); screen.blit(s2, r2)
    pygame.display.flip()
    