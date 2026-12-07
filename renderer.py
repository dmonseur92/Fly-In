import pygame
from maps import Zone, Map, ZoneType

class Renderer:

    def __init__(self, screen):
        self.screen = screen
        self.spacing = 150
        self.center = screen.get_rect().center
        self.font = pygame.font.SysFont(None, 40)
        self.back_button = pygame.Rect(20, 20, 250, 60)
        self.offset_x = 0
        self.offset_y = 0

    def center_map(self, map_data):
        min_x = min(zone.x for zone in map_data.zone_list)
        max_x = max(zone.x for zone in map_data.zone_list)
        min_y = min(zone.y for zone in map_data.zone_list)
        max_y = max(zone.y for zone in map_data.zone_list)

        width = self.screen.get_width() - 200
        height = self.screen.get_height() - 200

        range_x = max_x - min_x
        range_y = max_y - min_y

        scale_x = width / range_x if range_x else 300
        scale_y = height / range_y if range_y else 300

        self.spacing = min(scale_x, scale_y, 300)

        self.offset_x = self.screen.get_width() / 2 - ((min_x + max_x) / 2) * self.spacing
        self.offset_y = self.screen.get_height() / 2 - ((min_y + max_y) / 2) * self.spacing

    def grid_to_screen(self, x, y):
        screen_x = self .offset_x + x * self.spacing
        screen_y = self.offset_y + y * self.spacing
        return screen_x, screen_y

    def draw_zone(self, zone):
        position = self.grid_to_screen(zone.x, zone.y)
        try:
            color = pygame.Color(zone.color or "white")
        except ValueError:
            color = pygame.Color("white")
        pygame.draw.circle(self.screen, color, position, 40)
        font = pygame.font.SysFont(None, 36)
        text = font. render(f"0 / {zone.max_drones}", True, "white")
        position = self.grid_to_screen(zone.x - 0.15, zone.y + 0.25)
        self.screen.blit(text, position)

    def draw_zones(self, map_data):
        for zone in map_data.zone_list:
            self.draw_zone(zone)

    def draw_connections(self, map_data):
        zones = {zone.name: zone for zone in map_data.zone_list}

        for connection in map_data.connexion_list:
            start, end = connection.split("-")

            zone1 = zones[start]
            zone2 = zones[end]

            pos1 = self.grid_to_screen(zone1.x, zone1.y)
            pos2 = self.grid_to_screen(zone2.x, zone2.y)

            pygame.draw.line(self.screen, "white", pos1, pos2, 3)

    def draw_back_button(self):
        pygame.draw.rect(self.screen, "white", self.back_button, 2)
        text = self.font.render("BACK TO MENU", True, "white")
        text_rect = text.get_rect(center=self.back_button.center)
        self.screen.blit(text, text_rect)
