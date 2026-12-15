import pygame
from parsing import get_text_file
from renderer import Renderer
from menu import Menu
from maps import Map, Zone
from mouvement import Mouvement


pygame.init()

screen = pygame.display.set_mode((1680, 1400), pygame.RESIZABLE)
pygame.display.set_caption("FLY_IN 🐈")

def load_background(difficulty):
    backgrounds = {
        "easy": "img/background/castle.png",
        "medium": "img/background/forest.png",
        "hard": "img/background/terrace.png",
        "challenger": "img/background/throne.png",
    }

    image = pygame.image.load(backgrounds[difficulty]).convert()
    return pygame.transform.scale(image, screen.get_size())

menu_image = pygame.image.load(
    "img/background/catlooween.png"
).convert()

menu_background = pygame.transform.scale(menu_image, screen.get_size())

clock = pygame.time.Clock()
renderer = Renderer(screen)
menu = Menu(screen)
mouvement = Mouvement()

playing = False
map_data = None
running = True
moving = False

while running:
    i = 0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

        if playing and event.type == pygame.MOUSEBUTTONDOWN:
            if renderer.back_button.collidepoint(event.pos):
                playing = False
                menu.show_difficulties()

        if playing and event.type == pygame.MOUSEBUTTONDOWN:
             if renderer.move_button.collidepoint(event.pos):
                moving = True
                for drone in renderer.drones:
                    mouvement.move_drone(drone, map_data)


        if not playing:
            selected_map = menu.handle_event(event)
            if selected_map:
                map_data = get_text_file(str(selected_map))
                background = load_background(menu.chosen_difficulty)
                renderer.center_map(map_data)
                renderer.create_drones(map_data)
                print(map_data)
                playing = True
    if playing:
        screen.blit(background, (0, 0))
    else:
        screen.blit(menu_background, (0, 0))

    if playing:
        renderer.draw_connections(map_data)
        renderer.draw_zones(map_data)
        renderer.draw_drones()
        renderer.draw_back_button()
        renderer.draw_move_button()
    else:
        menu.draw()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
