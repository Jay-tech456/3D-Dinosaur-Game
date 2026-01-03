# Chrome Dinosaur 3D Game

A 3D twist on the classic Chrome Dinosaur game built in Unreal Engine 5!

## Features

- **3D Environment**: All obstacles exist in full 3D space
- **Random Dinosaur Movement**: The dinosaur moves randomly around the play area
- **Space Bar Jump**: Only control is jumping with the space bar
- **Dynamic Obstacles**: Random geometric shapes (cubes, spheres, cylinders, cones) spawn at varying positions, rotations, and scales
- **Real-time Spawning**: Obstacles continuously spawn and move toward the player

## Game Mechanics

- **Controls**: Press SPACEBAR to make the dinosaur jump
- **Objective**: Avoid the randomly spawning 3D obstacles
- **Movement**: The dinosaur moves randomly around the 3D space
- **Obstacles**: Various geometric shapes spawn at random positions with random movement patterns

## How to Run

1. **Prerequisites**: Unreal Engine 5.5 installed
2. **Open Project**: Open `MCPGameProject.uproject` in Unreal Engine
3. **Set Game Mode**: Ensure `BP_DinoGameMode` is set as the default game mode
4. **Run**: Press Play or Launch to start the game

## Project Structure

```
Content/DinoGame/
├── Blueprints/
│   ├── BP_DinoGameMode.uasset          # Main game mode
│   ├── BP_DinoCharacter.uasset         # Dinosaur character with random movement
│   ├── BP_DinoPlayerController.uasset  # Player controller with space bar jump
│   └── BP_ObstacleSpawner.uasset       # Spawns random 3D obstacles
├── Materials/
│   └── M_DinoBody.uasset               # Dinosaur material
├── Maps/
│   └── DinoGameLevel.umap              # Main game level
└── Animations/                         # (Future: dinosaur animations)
```

## Configuration

- **Input**: Space bar is mapped to jump action in `Config/DefaultInput.ini`
- **Game Settings**: Default map and game mode set in `Config/DefaultGame.ini`
- **Obstacle Settings**: Spawn rate, speed, and types configured in `BP_ObstacleSpawner`

## Future Enhancements

- Add dinosaur animations
- Implement scoring system
- Add sound effects
- Create game over/restart mechanics
- Add power-ups and special abilities
- Implement different difficulty levels

## Technical Details

- Built for Unreal Engine 5.5
- Uses Blueprint visual scripting
- Implements random movement algorithms
- Features dynamic obstacle generation
- 3D physics-based jumping mechanics
