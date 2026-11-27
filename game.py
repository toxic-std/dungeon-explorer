import pygame

#   Constantes
ANCHO = 800
ALTO = 600

#   Init
pygame.init()
screen = pygame.display.set_mode((ANCHO, ALTO))
clock = pygame.time.Clock()
running = True

#   Jugador
player_pos = pygame.Vector2(100,100)
player_vel = 10


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #   Background
    screen.fill("blue")

    #   Dibujo de un circulo
    pygame.draw.circle(screen, "red", player_pos, 40)
    
    #   Limpia la superficie en cada frame
    pygame.display.flip()

    #   Limita el framerate y lo vuelve deltatime
    dt = clock.tick(60) / 1000

pygame.quit()

