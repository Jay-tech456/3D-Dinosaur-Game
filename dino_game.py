#!/usr/bin/env python3
"""
3D Chrome Dinosaur Game - Python Version
A chaotic 3D-like twist on the classic Chrome Dinosaur game.
"""

import pygame
import random
import math
import sys
from typing import List, Tuple

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)

# Game settings
GROUND_Y = SCREEN_HEIGHT - 100
DINO_SIZE = 40
OBSTACLE_MIN_SIZE = 20
OBSTACLE_MAX_SIZE = 80
OBSTACLE_SPAWN_RATE = 0.02  # Probability per frame
OBSTACLE_SPEED = 5
JUMP_FORCE = -20
GRAVITY = 1
DINO_SPEED = 3

class Dinosaur:
    def __init__(self):
        self.x = SCREEN_WIDTH // 4
        self.y = GROUND_Y - DINO_SIZE
        self.vel_y = 0
        self.on_ground = True
        self.direction_timer = 0
        self.direction_duration = random.randint(30, 180)  # 0.5-3 seconds at 60 FPS
        self.move_direction = random.choice([-1, 0, 1])
        self.move_speed = random.uniform(0.5, 2.0)

    def update(self):
        # Apply gravity
        if not self.on_ground:
            self.vel_y += GRAVITY
            self.y += self.vel_y

            # Check ground collision
            if self.y >= GROUND_Y - DINO_SIZE:
                self.y = GROUND_Y - DINO_SIZE
                self.vel_y = 0
                self.on_ground = True

        # Random movement logic
        self.direction_timer += 1
        if self.direction_timer >= self.direction_duration:
            self.direction_timer = 0
            self.direction_duration = random.randint(30, 180)
            self.move_direction = random.choice([-1, 0, 1])
            self.move_speed = random.uniform(0.5, 2.0)

        # Apply horizontal movement
        if self.move_direction != 0:
            self.x += self.move_direction * self.move_speed * DINO_SPEED

            # Keep dinosaur on screen
            self.x = max(DINO_SIZE, min(SCREEN_WIDTH // 2, self.x))

    def jump(self):
        if self.on_ground:
            self.vel_y = JUMP_FORCE
            self.on_ground = False

    def draw(self, screen):
        # Draw dinosaur as a green circle
        pygame.draw.circle(screen, GREEN, (int(self.x), int(self.y + DINO_SIZE//2)), DINO_SIZE//2)

        # Add simple eyes
        eye_offset = DINO_SIZE // 4
        pygame.draw.circle(screen, BLACK, (int(self.x - eye_offset), int(self.y + DINO_SIZE//4)), 5)
        pygame.draw.circle(screen, BLACK, (int(self.x + eye_offset), int(self.y + DINO_SIZE//4)), 5)

class Obstacle:
    def __init__(self):
        # Random 3D-like positioning (using depth for size)
        self.depth = random.uniform(0.3, 1.0)  # Depth affects size and speed
        self.size = int(OBSTACLE_MIN_SIZE + (OBSTACLE_MAX_SIZE - OBSTACLE_MIN_SIZE) * self.depth)

        # Position in 3D space (x, y, z)
        self.x = SCREEN_WIDTH + random.randint(0, 200)
        self.y = random.randint(GROUND_Y - self.size * 2, GROUND_Y - self.size)
        self.z = self.depth * 100  # Z-depth for 3D effect

        # Random shape and color
        self.shape = random.choice(['cube', 'sphere', 'cylinder', 'cone'])
        self.color = random.choice([RED, BLUE, YELLOW, PURPLE, CYAN])

        # Movement
        self.speed = OBSTACLE_SPEED * (1 + self.depth)  # Closer = faster

    def update(self):
        self.x -= self.speed

    def draw(self, screen):
        # Calculate screen position with perspective
        screen_x = int(self.x)
        screen_y = int(self.y)

        # Size based on depth (closer = bigger)
        draw_size = max(5, int(self.size * self.depth))

        if self.shape == 'cube':
            # Draw cube with 3D effect
            rect = pygame.Rect(screen_x - draw_size//2, screen_y - draw_size//2, draw_size, draw_size)
            pygame.draw.rect(screen, self.color, rect)
            # Add 3D shading
            pygame.draw.line(screen, BLACK, (screen_x - draw_size//2, screen_y - draw_size//2),
                           (screen_x + draw_size//2, screen_y - draw_size//2), 2)
            pygame.draw.line(screen, BLACK, (screen_x - draw_size//2, screen_y - draw_size//2),
                           (screen_x - draw_size//2, screen_y + draw_size//2), 2)

        elif self.shape == 'sphere':
            pygame.draw.circle(screen, self.color, (screen_x, screen_y), draw_size//2)
            # Add highlight
            pygame.draw.circle(screen, WHITE, (screen_x - draw_size//4, screen_y - draw_size//4), draw_size//6)

        elif self.shape == 'cylinder':
            # Draw as rectangle with curved top/bottom
            rect = pygame.Rect(screen_x - draw_size//2, screen_y - draw_size//2, draw_size, draw_size)
            pygame.draw.rect(screen, self.color, rect)
            # Add curved ends
            pygame.draw.circle(screen, self.color, (screen_x, screen_y - draw_size//2), draw_size//2)
            pygame.draw.circle(screen, self.color, (screen_x, screen_y + draw_size//2), draw_size//2)

        elif self.shape == 'cone':
            # Draw triangle for cone
            points = [
                (screen_x, screen_y - draw_size//2),
                (screen_x - draw_size//2, screen_y + draw_size//2),
                (screen_x + draw_size//2, screen_y + draw_size//2)
            ]
            pygame.draw.polygon(screen, self.color, points)

    def collides_with(self, dino: Dinosaur) -> bool:
        # Simple circle-rectangle collision for now
        dino_center_x = dino.x
        dino_center_y = dino.y + DINO_SIZE//2
        obstacle_center_x = self.x
        obstacle_center_y = self.y

        distance = math.sqrt((dino_center_x - obstacle_center_x)**2 + (dino_center_y - obstacle_center_y)**2)
        return distance < (DINO_SIZE//2 + self.size//2)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("3D Chrome Dinosaur Game - Python Version")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)

        self.dinosaur = Dinosaur()
        self.obstacles: List[Obstacle] = []
        self.score = 0
        self.game_over = False
        self.last_spawn_time = 0

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not self.game_over:
                    self.dinosaur.jump()
                elif event.key == pygame.K_r and self.game_over:
                    self.reset_game()
                elif event.key == pygame.K_ESCAPE:
                    return False
        return True

    def update(self):
        if not self.game_over:
            self.dinosaur.update()

            # Spawn obstacles randomly
            if random.random() < OBSTACLE_SPAWN_RATE:
                self.obstacles.append(Obstacle())

            # Update obstacles
            for obstacle in self.obstacles[:]:
                obstacle.update()
                if obstacle.x < -100:
                    self.obstacles.remove(obstacle)
                    self.score += 1
                elif obstacle.collides_with(self.dinosaur):
                    self.game_over = True

    def draw(self):
        self.screen.fill(BLACK)

        # Draw ground
        pygame.draw.line(self.screen, WHITE, (0, GROUND_Y), (SCREEN_WIDTH, GROUND_Y), 3)

        # Draw dinosaur
        self.dinosaur.draw(self.screen)

        # Draw obstacles
        for obstacle in self.obstacles:
            obstacle.draw(self.screen)

        # Draw UI
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

        if self.game_over:
            # Game over screen
            game_over_text = self.font.render("GAME OVER!", True, RED)
            restart_text = self.font.render("Press R to Restart", True, WHITE)
            final_score_text = self.font.render(f"Final Score: {self.score}", True, YELLOW)

            self.screen.blit(game_over_text, (SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 - 50))
            self.screen.blit(final_score_text, (SCREEN_WIDTH//2 - 80, SCREEN_HEIGHT//2))
            self.screen.blit(restart_text, (SCREEN_WIDTH//2 - 100, SCREEN_HEIGHT//2 + 50))

        # Instructions
        if not self.game_over:
            instructions = self.font.render("SPACE: Jump | ESC: Quit", True, WHITE)
            self.screen.blit(instructions, (SCREEN_WIDTH//2 - 120, 10))

        pygame.display.flip()

    def reset_game(self):
        self.dinosaur = Dinosaur()
        self.obstacles.clear()
        self.score = 0
        self.game_over = False

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()

def main():
    print("🎮 3D Chrome Dinosaur Game - Python Version")
    print("🐉 Dinosaur moves randomly - avoid 3D obstacles!")
    print("🎯 SPACEBAR to jump - that's your only control!")
    print("❌ ESC to quit")
    print("\nStarting game...")

    game = Game()
    game.run()

if __name__ == "__main__":
    main()
