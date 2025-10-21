# Ping Pong Game

A classic two-player Ping Pong game built with Python using the Turtle graphics library.

## Game Description

This is a modern implementation of the classic Pong arcade game. Two players can compete against each other by controlling paddles to hit a ball back and forth.

## How to Play

- **Player 1 (Right Paddle)**: 
  - Up Arrow Key: Move paddle up
  - Down Arrow Key: Move paddle down

- **Player 2 (Left Paddle)**:
  - 'W' Key: Move paddle up
  - 'S' Key: Move paddle down

The ball will reset to the center when it passes a paddle.

## Installation Instructions

### Pre-compiled Version (Easiest)

1. Download the `PingPong.zip` file
2. Extract the zip file
3. For Mac users:
   - Double click the `PingPong.app` to start the game
   - If you get a security warning, go to System Preferences > Security & Privacy and allow the app to run

### Running from Source Code (For Developers)

#### Requirements:
- Python 3.6 or higher
- Turtle graphics library (comes with Python)

#### Steps:
1. Clone or download this repository
2. Open a terminal in the game directory
3. Run the game:
   ```bash
   python3 main.py
   ```

## Building from Source

If you want to create your own executable:

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Build the executable:
   ```bash
   pyinstaller --onefile --windowed --name PingPong main.py
   ```

3. Find the executable in the `dist` folder

## System Requirements

- **Operating System**: macOS 10.15 or later
- **Processor**: Any modern processor (2010 or newer)
- **Memory**: 256MB RAM or more
- **Storage**: 50MB free space
- **Display**: Any display capable of 800x600 resolution

## Troubleshooting

1. If the game won't start:
   - Make sure you have Python installed (if running from source)
   - Check if you have sufficient permissions to run the application

2. If the controls don't work:
   - Make sure no other application is capturing the keyboard input
   - Click on the game window to ensure it has focus

## Credits

Created by MonJarvis as a fun project using Python and Turtle graphics.

## License

This project is open source and available under the MIT License.
