import pygame
import random

from config import WIDTH, HEIGHT, NUM_OBSTACLES, GOAL_RADIUS


class Environment:

    def __init__(self):

        self.obstacles = []
        self.goal = None

        self.generate_obstacles()
        self.generate_goal()

    # =====================================
    # Generate Obstacles
    # =====================================
    def generate_obstacles(self):

        # Robot spawn protection area
        SAFE_ZONE = pygame.Rect(
            50,   # x
            50,   # y
            150,  # width
            150   # height
        )

        for _ in range(NUM_OBSTACLES):

            while True:

                x = random.randint(100, WIDTH - 150)
                y = random.randint(50, HEIGHT - 100)

                w = random.randint(60, 120)
                h = random.randint(40, 80)

                obstacle = pygame.Rect(x, y, w, h)

                # Don't place obstacle near spawn
                if not obstacle.colliderect(SAFE_ZONE):

                    self.obstacles.append(
                        obstacle
                    )

                    break

    # =====================================
    # Generate Goal
    # =====================================
    def generate_goal(self):

        while True:

            x = random.randint(
                WIDTH // 2,
                WIDTH - 50
            )

            y = random.randint(
                50,
                HEIGHT - 50
            )

            self.goal = (x, y)

            break

    # =====================================
    # Draw Environment
    # =====================================
    def draw(self, screen):

        # Obstacles
        for obstacle in self.obstacles:

            pygame.draw.rect(
                screen,
                (120, 120, 120),
                obstacle
            )

        # Goal
        pygame.draw.circle(
            screen,
            (0, 255, 0),
            self.goal,
            GOAL_RADIUS
        )