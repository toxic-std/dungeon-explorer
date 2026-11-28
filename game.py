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
player_vel = 100
player_tam = 50

def dibujar_jugador():
    pygame.draw.rect(screen, "red", (player_pos.x, player_pos.y, player_tam, player_tam))

def obtener_direccion():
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

    return direccion

def mover_jugador(dt):
    global player_pos

    direccion = obtener_direccion()
    player_pos += direccion * player_vel * dt

    #   Limitacion de la pantalla
    player_pos.x = max(0, min(player_pos.x, screen.get_width() - player_tam))
    player_pos.y = max(0, min(player_pos.y, screen.get_height() - player_tam))

#   funcion que actualiza todo lo correspondiente a juego
#   Jugador, enemigos, etc
def act_juego(dt):
    mover_jugador(dt)

def dibujar_juego():

    #   Background
    screen.fill("blue")

    dibujar_jugador()

    #   Limpia la superficie en cada frame
    pygame.display.flip()


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #   Limita el framerate y lo vuelve deltatime
    dt = clock.tick(60) / 1000

    #   Inputs
    act_juego(dt)

    #   Dibujar
    dibujar_juego()

pygame.quit()

