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
player_tam = 10

#   Limita el framerate y lo vuelve deltatime
dt = clock.tick(60) / 1000


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #   Inputs
    teclado = pygame.key.get_pressed()
    direccion = pygame.Vector2(0,0)

    if teclado[pygame.K_d]:
        direccion.x += 1
    if teclado[pygame.K_a]:
        direccion.x -= 1
    if teclado[pygame.K_w]:
        direccion.y -= 1
    if teclado[pygame.K_s]:
        direccion.y += 1

    if direccion.length() > 0:
        direccion = direccion.normalize()
    
    player_pos += direccion * player_vel * dt

    #   Limitacion de la pantalla
    player_pos.x = max(player_tam, min(player_pos.x, screen.get_width() - player_tam))
    player_pos.y = max(player_tam, min(player_pos.y, screen.get_height() - player_tam))

    #   Background
    screen.fill("blue")

    #   Dibujo de un circulo
    pygame.draw.circle(screen, "red", player_pos, player_tam)
    
    #   Limpia la superficie en cada frame
    pygame.display.flip()

    

pygame.quit()

