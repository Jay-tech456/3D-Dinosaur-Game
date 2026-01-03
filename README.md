# 3D Chrome Dinosaur Game

A thrilling 3D twist on the classic Chrome Dinosaur game, built with Unreal Engine 5.5! Navigate through a chaotic 3D obstacle course where the dinosaur moves randomly and you can only jump with the space bar.

## 🎮 Game Features

- **True 3D Environment**: All obstacles exist in full 3D space with random positions, rotations, and scales
- **Unpredictable Dinosaur Movement**: The dinosaur moves randomly in all directions with varying speeds
- **Minimalist Controls**: Only SPACEBAR for jumping - pure skill-based gameplay
- **Dynamic Obstacle Generation**: Cubes, spheres, cylinders, and cones spawn continuously at random locations
- **Real-time Physics**: Full Unreal Engine physics simulation for realistic jumping and collisions

## 🎯 Gameplay

- **Objective**: Avoid the randomly spawning 3D obstacles while the dinosaur moves unpredictably
- **Controls**: Press SPACEBAR to jump over obstacles
- **Challenge**: The dinosaur's random movement patterns make each playthrough unique and challenging
- **Survival**: How long can you survive the chaotic 3D obstacle course?

## 🚀 Quick Start

### Option 1: Python Version (Recommended for Local Play)

#### Prerequisites
- Python 3.8+ installed on your system
- pip package manager

#### Installation & Running
1. Clone this repository:
   ```bash
   git clone https://github.com/Jay-tech456/3D-Dinosaur-Game.git
   cd 3D-Dinosaur-Game
   ```

2. Switch to Python version branch:
   ```bash
   git checkout python-version
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the game:
   ```bash
   python dino_game.py
   ```

5. Play the game:
   - Use SPACEBAR to jump and avoid obstacles
   - Press R to restart when game over
   - Press ESC to quit

### Option 2: Unreal Engine Version

#### Prerequisites
- Unreal Engine 5.5 installed on your system

#### Installation & Running
1. Clone this repository and checkout main branch:
   ```bash
   git clone https://github.com/Jay-tech456/3D-Dinosaur-Game.git
   cd 3D-Dinosaur-Game
   git checkout main  # or stay on default branch
   ```

2. Open the project in Unreal Engine:
   - Double-click `Dinosaur3DGame.uproject`
   - Allow Unreal Engine to build the project (first time only)

3. Play the game:
   - Click the "Play" button in the Unreal Editor
   - Use SPACEBAR to jump and avoid obstacles

## 🏗️ Project Structure

```
3D-Dinosaur-Game/
├── Content/
│   └── DinoGame/
│       ├── Blueprints/
│       │   ├── BP_DinoGameMode.uasset          # Game mode and rules
│       │   ├── BP_DinoCharacter.uasset         # Dinosaur with random movement
│       │   ├── BP_DinoPlayerController.uasset  # Space bar jump controls
│       │   └── BP_ObstacleSpawner.uasset       # 3D obstacle generation
│       ├── Materials/
│       │   └── M_DinoBody.uasset               # Dinosaur visual material
│       ├── Maps/
│       │   └── DinoGameLevel.umap              # Main game level
│       └── Animations/                         # Future: dinosaur animations
├── Config/
│   ├── DefaultGame.ini          # Game settings and default map
│   ├── DefaultInput.ini         # Space bar jump input mapping
│   └── DefaultEngine.ini        # Engine configuration
├── Source/
│   └── Dinosaur3DGame/          # C++ game module
├── Plugins/                     # (Removed for clean distribution)
└── Dinosaur3DGame.uproject      # Unreal Engine project file
```

## 🎨 Game Mechanics Details

### Dinosaur Movement
- Random direction changes every 0.5-3 seconds
- Movement speed varies between 0.3-1.0 scale
- Smooth rotation to match movement direction

### Obstacle Generation
- **Spawn Rate**: 2 obstacles per second
- **Obstacle Types**: Cube, Sphere, Cylinder, Cone
- **Position Range**: X/Y: -500 to 500, Z: 50-200
- **Random Properties**: Scale (0.5-2.0x), full 360° rotations
- **Movement**: Continuous downward motion at 800 units/second

### Physics & Controls
- **Jump Height**: 600 units with air control
- **Collision**: Capsule-based character collision
- **Camera**: Fixed isometric view for optimal gameplay

## 🛠️ Technical Implementation

- **Engine**: Unreal Engine 5.5
- **Scripting**: Blueprint Visual Scripting
- **Physics**: Built-in Unreal Physics
- **Input**: Enhanced Input System with space bar mapping
- **Rendering**: Forward rendering with atmospheric lighting

## 🎯 Development Notes

This project demonstrates:
- Random movement algorithms in 3D space
- Dynamic actor spawning and management
- Physics-based character controls
- Blueprint-based game logic implementation
- Clean project structure for Unreal Engine games

## 🤝 Contributing

Feel free to fork this project and add your own twists! Some ideas:
- Add scoring system
- Implement power-ups
- Create different difficulty levels
- Add sound effects and music
- Create multiple dinosaur skins
- Add game over/restart mechanics

## 📝 License

This project is open source and available under the MIT License.

---

**Challenge yourself**: Can you survive longer than 60 seconds in this chaotic 3D world? 🦕✨
