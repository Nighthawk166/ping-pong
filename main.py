import pygame
from game.game_engine import GameEngine

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Initialize game engine
engine = GameEngine(WIDTH, HEIGHT)

def main():
    running = True
    while running:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Game logic
        engine.handle_input()
        engine.update()

        # Rendering
        SCREEN.fill(BLACK)
        engine.render(SCREEN)

        # Update the display
        pygame.display.flip()

        # Control frame rate
        clock.tick(FPS)

    # Quit pygame cleanly
    pygame.quit()
    quit()

if __name__ == "__main__":
    main()
