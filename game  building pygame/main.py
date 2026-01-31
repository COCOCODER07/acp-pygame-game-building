import pygame

pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Basic Screen")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))

    pygame.draw.circle(screen, (0, 0, 255), (300, 200), 40)
    pygame.draw.rect(screen, (255, 0, 0), (100, 300, 100, 50))

    pygame.display.update()

pygame.quit()