#!/usr/bin/env python3
"""
Simple test version of the 3D Chrome Dinosaur Game
Runs without pygame for basic functionality testing
"""

import random
import time
import os

class Dinosaur:
    def __init__(self):
        self.x = 300
        self.y = 400
        self.vel_y = 0
        self.on_ground = True
        self.direction_timer = 0
        self.direction_duration = random.randint(30, 180)
        self.move_direction = random.choice([-1, 0, 1])
        self.move_speed = random.uniform(0.5, 2.0)

    def update(self):
        if not self.on_ground:
            self.vel_y += 1
            self.y += self.vel_y
            if self.y >= 400:
                self.y = 400
                self.vel_y = 0
                self.on_ground = True

        self.direction_timer += 1
        if self.direction_timer >= self.direction_duration:
            self.direction_timer = 0
            self.direction_duration = random.randint(30, 180)
            self.move_direction = random.choice([-1, 0, 1])
            self.move_speed = random.uniform(0.5, 2.0)

        if self.move_direction != 0:
            self.x += self.move_direction * self.move_speed * 3
            self.x = max(40, min(600, self.x))

    def jump(self):
        if self.on_ground:
            self.vel_y = -20
            self.on_ground = False

    def __str__(self):
        return f"Dinosaur at ({self.x:.1f}, {self.y:.1f}) - Direction: {self.move_direction}, Speed: {self.move_speed:.1f}"

class Obstacle:
    def __init__(self):
        self.depth = random.uniform(0.3, 1.0)
        self.size = int(20 + (60 - 20) * self.depth)
        self.x = 1200 + random.randint(0, 200)
        self.y = random.randint(300, 400)
        self.speed = 5 * (1 + self.depth)
        self.shape = random.choice(['cube', 'sphere', 'cylinder', 'cone'])
        self.color = random.choice(['RED', 'BLUE', 'YELLOW', 'PURPLE', 'CYAN'])

    def update(self):
        self.x -= self.speed

    def __str__(self):
        return f"{self.color} {self.shape} at ({self.x:.1f}, {self.y:.1f}) - Size: {self.size}"

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def main():
    print("🐉 3D Chrome Dinosaur Game - Test Version")
    print("🎮 This version runs without graphics for testing")
    print("🎯 Press SPACE to jump, ESC to quit")
    print("\nStarting game simulation...\n")

    dinosaur = Dinosaur()
    obstacles = []
    score = 0
    frame = 0
    game_over = False

    try:
        while not game_over:
            frame += 1

            # Clear screen and show game state
            clear_screen()
            print("🐉 3D CHROME DINOSAUR GAME - TEST MODE")
            print("=" * 50)
            print(f"Score: {score}")
            print(f"Frame: {frame}")
            print(dinosaur)

            # Show obstacles
            print("\n📦 OBSTACLES:")
            for i, obs in enumerate(obstacles[:5]):  # Show first 5 obstacles
                print(f"  {i+1}. {obs}")

            # Update dinosaur
            dinosaur.update()

            # Spawn obstacles randomly
            if random.random() < 0.02:
                obstacles.append(Obstacle())

            # Update obstacles
            for obstacle in obstacles[:]:
                obstacle.update()
                if obstacle.x < -100:
                    obstacles.remove(obstacle)
                    score += 1
                elif abs(obstacle.x - dinosaur.x) < 50 and abs(obstacle.y - dinosaur.y) < 50:
                    game_over = True
                    print("💥 COLLISION! Game Over!")

            # Auto-jump occasionally for demo
            if frame % 120 == 0:  # Every 2 seconds
                dinosaur.jump()
                print("🤾 Auto-jump for demo!")

            # Check for user input (basic)
            time.sleep(0.1)  # Slow down for readability

            # Auto-end after 100 frames for demo
            if frame >= 100:
                print("\n⏰ Demo ended after 100 frames")
                break

    except KeyboardInterrupt:
        print("\n👋 Game interrupted by user")

    print("\n🎊 FINAL SCORE:")
    print(f"   You survived {score} obstacles!")
    print(f"   Game ran for {frame} frames")

    print("\n📋 To run the full graphical version:")
    print("   1. Install pygame: pip install pygame")
    print("   2. Run: python dino_game.py")

if __name__ == "__main__":
    main()
