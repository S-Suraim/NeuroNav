import pygame
import math

from config import *
from environment import Environment

# ==========================================
# Initialize Pygame
# ==========================================
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("NeuroNav - Reflex Robot")

clock = pygame.time.Clock()

# ==========================================
# Environment
# ==========================================
env = Environment()

# ==========================================
# Font
# ==========================================
font = pygame.font.SysFont(None, 30)

# ==========================================
# Robot Properties
# ==========================================
robot_x = 100
robot_y = 100

robot_angle = 0

robot_speed = 3
turn_speed = 5

# ==========================================
# Statistics
# ==========================================
goals_reached = 0
distance_travelled = 0
obstacles_avoided = 0

reflex_active = False
previous_reflex_state = False

# ==========================================
# Sensor Function
# ==========================================
def draw_sensor(screen, start_x, start_y,
                angle, color, obstacles):

    for distance in range(SENSOR_RANGE):

        x = start_x + math.cos(
            math.radians(angle)
        ) * distance

        y = start_y + math.sin(
            math.radians(angle)
        ) * distance

        for obstacle in obstacles:

            if obstacle.collidepoint(x, y):

                pygame.draw.circle(
                    screen,
                    (255, 255, 255),
                    (int(x), int(y)),
                    3
                )

                pygame.draw.line(
                    screen,
                    color,
                    (int(start_x), int(start_y)),
                    (int(x), int(y)),
                    2
                )

                return distance

    end_x = start_x + math.cos(
        math.radians(angle)
    ) * SENSOR_RANGE

    end_y = start_y + math.sin(
        math.radians(angle)
    ) * SENSOR_RANGE

    pygame.draw.line(
        screen,
        color,
        (int(start_x), int(start_y)),
        (int(end_x), int(end_y)),
        2
    )

    return SENSOR_RANGE


# ==========================================
# Sensor Colors
# ==========================================
sensor_colors = [
    (0, 255, 255),    # Far Left
    (0, 255, 0),      # Left
    (255, 255, 0),    # Front
    (255, 120, 0),    # Right
    (255, 0, 0)       # Far Right
]

# ==========================================
# Main Loop
# ==========================================
running = True

while running:

    clock.tick(FPS)

    # ======================================
    # Events
    # ======================================
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # ======================================
    # Background
    # ======================================
    screen.fill((20, 20, 20))

    # ======================================
    # Draw Environment
    # ======================================
    env.draw(screen)

    # ======================================
    # Read All Sensors
    # ======================================
    sensor_values = []

    for i, offset in enumerate(SENSOR_ANGLES):

        distance = draw_sensor(
            screen,
            robot_x,
            robot_y,
            robot_angle + offset,
            sensor_colors[i],
            env.obstacles
        )

        sensor_values.append(distance)

    # ======================================
    # Goal Information
    # ======================================
    goal_x, goal_y = env.goal

    goal_angle = math.degrees(
        math.atan2(
            goal_y - robot_y,
            goal_x - robot_x
        )
    )

    angle_diff = (
        goal_angle - robot_angle + 180
    ) % 360 - 180

    # ======================================
    # Reflex Navigation
    # ======================================
    front_sensor = sensor_values[2]

    if front_sensor < 50:

        reflex_active = True

        # Find safest direction
        best_sensor = sensor_values.index(
            max(sensor_values)
        )

        best_offset = SENSOR_ANGLES[
            best_sensor
        ]

        # Strong reflex turn
        robot_angle += best_offset * 0.20

    else:

        reflex_active = False

        # Goal seeking
        if angle_diff > 5:

            robot_angle += turn_speed

        elif angle_diff < -5:

            robot_angle -= turn_speed

    # ======================================
    # Count Avoidance Events
    # ======================================
    if reflex_active and not previous_reflex_state:

        obstacles_avoided += 1

    previous_reflex_state = reflex_active

    # ======================================
    # Move Robot
    # ======================================
    dx = math.cos(
        math.radians(robot_angle)
    ) * robot_speed

    dy = math.sin(
        math.radians(robot_angle)
    ) * robot_speed

    robot_x += dx
    robot_y += dy

    distance_travelled += robot_speed

    # ======================================
    # Boundary Protection
    # ======================================
    if robot_x < ROBOT_RADIUS:

        robot_x = ROBOT_RADIUS
        robot_angle = 0

    if robot_x > WIDTH - ROBOT_RADIUS:

        robot_x = WIDTH - ROBOT_RADIUS
        robot_angle = 180

    if robot_y < ROBOT_RADIUS:

        robot_y = ROBOT_RADIUS
        robot_angle = 90

    if robot_y > HEIGHT - ROBOT_RADIUS:

        robot_y = HEIGHT - ROBOT_RADIUS
        robot_angle = -90

    # ======================================
    # Draw Robot
    # ======================================
    pygame.draw.circle(
        screen,
        (0, 150, 255),
        (int(robot_x), int(robot_y)),
        ROBOT_RADIUS
    )

    # ======================================
    # Direction Arrow
    # ======================================
    arrow_x = robot_x + math.cos(
        math.radians(robot_angle)
    ) * 30

    arrow_y = robot_y + math.sin(
        math.radians(robot_angle)
    ) * 30

    pygame.draw.line(
        screen,
        (255, 255, 255),
        (int(robot_x), int(robot_y)),
        (int(arrow_x), int(arrow_y)),
        3
    )

    # ======================================
    # Goal Check
    # ======================================
    distance_to_goal = math.sqrt(
        (goal_x - robot_x) ** 2 +
        (goal_y - robot_y) ** 2
    )

    if distance_to_goal < GOAL_RADIUS + 10:

        goals_reached += 1

        env.generate_goal()

    # ======================================
    # HUD
    # ======================================
    screen.blit(
        font.render(
            f"Goal Dist: {int(distance_to_goal)}",
            True,
            (255, 255, 255)
        ),
        (10, 10)
    )

    screen.blit(
        font.render(
            f"Goals: {goals_reached}",
            True,
            (255, 255, 255)
        ),
        (10, 40)
    )

    screen.blit(
        font.render(
            f"Distance: {int(distance_travelled)}",
            True,
            (255, 255, 255)
        ),
        (10, 70)
    )

    screen.blit(
        font.render(
            f"Avoided: {obstacles_avoided}",
            True,
            (255, 255, 255)
        ),
        (10, 100)
    )

    status = (
        "REFLEX"
        if reflex_active
        else "GOAL SEEK"
    )

    screen.blit(
        font.render(
            f"Mode: {status}",
            True,
            (255, 255, 255)
        ),
        (10, 130)
    )

    screen.blit(
        font.render(
            f"Front: {int(front_sensor)}",
            True,
            (255, 255, 255)
        ),
        (10, 160)
    )

    pygame.display.flip()

pygame.quit()