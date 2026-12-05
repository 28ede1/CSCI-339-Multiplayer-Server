
import pygame
from player import Player


class Game:
    def __init__(self,  server, player_name, width=800, height=600):

        pygame.init()

        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Game Test")

        self.clock = pygame.time.Clock()
        self.running = True
        self.player = Player(width / 2 - 20, height / 2 - 20)

        self.server = server
        self.player_name = player_name
        self.players_dict_by_name = {}
        joined = self.server.gameserver.AddPlayer(self.player_name, self.player)

        if not joined:
            pygame.quit()
            raise SystemExit(f"'{self.player_name}' is already taken.")

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def handle_input(self):
        keys = pygame.key.get_pressed()

        dx = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
        dy = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])

        direction = pygame.Vector2(dx, dy)

        if direction.length() > 0:
            direction = direction.normalize()

        return direction

    def update_local_player(self, dt):
        direction = self.handle_input()

        self.player.move(direction.x, direction.y, dt)
        self.player.constrain(self.width, self.height)

    def sync_players(self):
        self.players_dict_by_name = self.server.gameserver.UpdateServerState(self.player_name, self.player.x, self.player.y)

    def render(self):

        self.screen.fill((255, 255, 255))

        for player in self.players_dict_by_name.values():
            pygame.draw.rect(
                self.screen,
                player["color"],
                (
                    int(player["x"]),
                    int(player["y"]),
                    player["size"],
                    player["size"]
                )
            )

        pygame.display.flip()

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000

            self.handle_events()
            self.update_local_player(dt)
            self.sync_players()
            self.render()

        pygame.quit()
