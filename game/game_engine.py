import pygame
from .paddle import Paddle
from .ball import Ball

# Constants
WHITE = (255, 255, 255)
SCORE_FONT = "Arial"
FONT_SIZE = 30

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height

        # Paddle dimensions
        self.paddle_width = 10
        self.paddle_height = 100

        # Create player and AI paddles
        self.player = Paddle(10, height // 2 - self.paddle_height // 2, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - self.paddle_height // 2, self.paddle_width, self.paddle_height)

        # Create the ball
        self.ball = Ball(width // 2, height // 2, 10, 10, width, height)

        # Scoring
        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont(SCORE_FONT, FONT_SIZE)

        # AI settings
        self.ai_speed = 6  # Limit AI paddle movement speed

    def handle_input(self):
        """Handle keyboard input for player movement."""
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        """Update game logic (ball movement, collisions, scoring, AI behavior)."""
        self.ball.move()
        self.ball.check_collision(self.player, self.ai)

        # Check for scoring conditions
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x + self.ball.width >= self.width:
            self.player_score += 1
            self.ball.reset()

        # Update AI paddle movement
        self.ai_track_ball()

    def ai_track_ball(self):
        """Make the AI paddle track the ball position intelligently."""
        ball_center = self.ball.y + self.ball.height // 2
        ai_center = self.ai.y + self.ai.height // 2

        # Move AI towards ball with limited speed
        if ai_center < ball_center - 10:
            self.ai.move(self.ai_speed, self.height)
        elif ai_center > ball_center + 10:
            self.ai.move(-self.ai_speed, self.height)

    def render(self, screen):
        """Draw all game elements: paddles, ball, center line, and scores."""
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())

        # Draw center line
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # Render scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))
