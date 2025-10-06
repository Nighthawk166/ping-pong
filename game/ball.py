import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        # Initial positions
        self.original_x = x
        self.original_y = y

        # Current position
        self.x = x
        self.y = y
        self.width = width
        self.height = height

        # Screen bounds
        self.screen_width = screen_width
        self.screen_height = screen_height

        # Speed and direction
        self.speed = 5
        self.velocity_x = random.choice([-self.speed, self.speed])
        self.velocity_y = random.choice([-3, 3])

    def move(self):
        """Move the ball and handle bouncing off top/bottom edges."""
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Bounce off top/bottom walls
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            self.y = max(0, min(self.y, self.screen_height - self.height))  # prevent going out of bounds

    def check_collision(self, player, ai):
        """Reverse horizontal direction if ball hits a paddle."""
        if self.rect().colliderect(player.rect()) or self.rect().colliderect(ai.rect()):
            self.velocity_x *= -1
            # Slight random angle change for realistic bounce
            self.velocity_y += random.choice([-1, 1])
            # Prevent ball from 'sticking' into paddle
            if self.velocity_x > 0:
                self.x = player.rect().right
            else:
                self.x = ai.rect().left - self.width

    def reset(self):
        """Reset ball to center and reverse direction."""
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x = random.choice([-self.speed, self.speed])
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        """Return pygame.Rect for collision detection."""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self, screen, color=(255, 255, 255)):
        """Draw the ball on the screen."""
        pygame.draw.rect(screen, color, self.rect())
