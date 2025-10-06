import pygame

class Paddle:
    def __init__(self, x, y, width, height, speed=7):
        """Initialize paddle position, size, and speed."""
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed

    def move(self, dy, screen_height):
        """Move paddle vertically by dy while keeping it inside screen bounds."""
        self.y += dy
        # Prevent paddle from going out of screen
        self.y = max(0, min(self.y, screen_height - self.height))

    def rect(self):
        """Return the rectangular area of the paddle for collision detection."""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def auto_track(self, ball, screen_height, reaction_speed=0.08):
        """
        Make the AI paddle follow the ball smoothly.
        reaction_speed: how quickly the paddle reacts (lower = slower)
        """
        ball_center = ball.y + ball.height / 2
        paddle_center = self.y + self.height / 2

        # Difference between paddle center and ball center
        diff = ball_center - paddle_center

        # AI moves only partway toward the ball each frame (for smoother movement)
        self.y += diff * reaction_speed

        # Keep paddle within screen boundaries
        self.y = max(0, min(self.y, screen_height - self.height))
