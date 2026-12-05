
import pygame
from player import Player


class Game:
    def __init__(self,  server, clientName, width=800, height=600):

        pygame.init()

        self.server = server
        self.clientName = clientName

        self.width = width
        self.height = height

        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Game")

        self.clock = pygame.time.Clock()
        self.running = True
        
        self.player = Player(width / 2 - 20, height / 2 - 20)
        self.server.gameserver.AddPlayer(clientName, self.player)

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

    def update(self, dt):
        direction = self.handle_input()

        self.player.move(direction.x, direction.y, dt)
        self.player.constrain(self.width, self.height)
        self.server.gameserver.UpdateServerState(self.clientName, self.player.x, self.player.y)

    def render(self):

        self.screen.fill((255, 255, 255))



        pygame.draw.rect(
            self.screen,
            (70, 150, 255),
            (
                int(self.player.x),
                int(self.player.y),
                self.player.size,
                self.player.size
            )
        )

        player_dict = self.server.gameserver.GetClientState()

        for connectedClient in player_dict:
            if connectedClient != self.clientName:
                player = player_dict[connectedClient]
                pygame.draw.rect(
                    self.screen,
                    (70, 150, 255),
                    (
                        int(player["x"]),
                        int(player["y"]),
                        player["size"],
                        player["size"]
                    )
                )

        # updates entire display with completed frame
        pygame.display.flip()

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000

            self.handle_events()
            self.update(dt)
            self.render()

        pygame.quit()
