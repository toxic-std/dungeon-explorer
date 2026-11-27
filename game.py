import pygame

#   Variables globales
ANCHO = 800
ALTO = 600

#   Init
pygame.init()
screen = pygame.display.set_mode((ALTO, ALTO))
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("blue")

    #   Dibujo de un circulo
    pygame.draw.circle(screen, "red", (200,200), 40)
    
    #   Limpia la superficie en cada frame
    pygame.display.flip()

    #   Limita el framerate y lo vuelve deltatime
    dt = clock.tick(60) / 1000

pygame.quit()

