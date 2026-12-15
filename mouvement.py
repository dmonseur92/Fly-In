


class Mouvement:
    def get_next_zones(self, drone, map_data):
        zones = {zone.name: zone for zone in map_data.zone_list}
        next_zones = []

        for connection in map_data.connexion_list:
            start, end = connection.split("-")

            if start == drone.current_zone.name:
                next_zones.append(zones[end])

            elif end == drone.current_zone.name:
                next_zones.append(zones[start])

        return next_zones

    def reserve_zone(self, zone):
        if zone.start is False and zone.end is False:
            zone.reserved += 1

    def free_zone(self, zone):
        if zone.start is False and zone.end is False:
            zone.reserved -= 1

    def move_drone(self, drone, map_data):
        next_zones = self.get_next_zones(drone, map_data)

        for zone in next_zones:
            if zone.reserved  < zone.max_drones:
                if zone == drone.previous_zone:
                    continue
                self.free_zone(drone.current_zone)
                self.reserve_zone(zone)
                drone.previous_zone = drone.current_zone
                drone.current_zone = zone
                break
