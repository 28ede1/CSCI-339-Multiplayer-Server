class Player:
    def __init__(self, x, y, size=40, speed=250):
        self.x = x
        self.y = y
        self.size = size
        self.speed = speed

    def move(self, dx, dy, dt):
        self.x += dx * self.speed * dt
        self.y += dy * self.speed * dt

    def constrain(self, width, height):
        self.x = max(0, min(self.x, width - self.size))
        self.y = max(0, min(self.y, height - self.size))
