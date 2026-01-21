<<<<<<< HEAD
# ⚡ Tasky - Modern Macro Player

Tasky is a modern macro player for Windows inspired by TinyTask and compatible with InformaalTask recording files.

## Features

- **Modern UI**: Dark theme with yellow/gold lightning accent
- **Custom Title Bar**: Gradient header with app controls
- **Macro Playback**: Full support for InformaalTask-style macro files
- **Playback Controls**: Start, Pause, Resume, Stop functionality
- **Speed Control**: Adjustable speed multiplier (1x, 2x, 10x, 100x+)
- **Loop Mode**: Continuous playback option
- **Compact Mode**: TinyTask-like minimal interface
- **Always On Top**: Keep window above other applications
- **Timeline View**: Visual display of macro events

## Supported Macro Events

Tasky supports the following InformaalTask event types:

- `MOVE|x,y` - Move mouse to coordinates
- `MOUSE_DOWN|left/right` - Press mouse button
- `MOUSE_UP|left/right` - Release mouse button  
- `KEY_DOWN|key` - Press keyboard key
- `KEY_UP|key` - Release keyboard key

## File Format

Macro files use the InformaalTask format:
```
# Comment lines start with #
TYPE|DELAY|DATA

# Examples:
MOVE|0.500|100,200
MOUSE_DOWN|0.100|left
KEY_DOWN|0.050|ctrl
KEY_UP|0.050|ctrl
MOUSE_UP|0.100|left
```

## Installation

### Requirements

- Python 3.7 or higher
- Windows operating system
- PyAutoGUI
- Tkinter (included with Python)

### Setup

1. Clone or download the project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

## Building the Executable

Tasky can be built into a standalone .exe file using PyInstaller:

### Method 1: Using the build script
```bash
python build.py
```

### Method 2: Manual PyInstaller command
```bash
pyinstaller --onefile --windowed --name Tasky app.py
```

The executable will be created in the `dist` folder.

## Usage

1. **Load a Macro**: Click "Load Macro" and select a .txt macro file
2. **Configure Settings**: 
   - Set speed multiplier (e.g., 2.0 for 2x speed)
   - Enable "Loop" for continuous playback
   - Enable "Top" to keep window on top
3. **Control Playback**:
   - Click "Start" to begin execution
   - Use "Pause/Resume" to control playback
   - Click "Stop" to end execution
4. **Compact Mode**: Toggle "Compact" for a minimal interface

## UI Modes

### Full Mode
- Timeline display showing all macro events
- Complete control panel
- File operations and speed controls

### Compact Mode  
- TinyTask-like minimal interface
- Only essential playback buttons
- Reduced window size (250x120)

## Technical Details

- **Threading**: Macro execution runs in a background thread
- **Thread Safety**: UI updates are safely handled from worker threads
- **Event Timing**: Original delays are divided by speed multiplier
- **Error Handling**: Robust error handling for file parsing and execution

## Keyboard Shortcuts

The application uses standard Windows controls:
- Drag window by the header to move
- Use checkboxes to toggle features
- Click buttons to control playback

## Troubleshooting

### Common Issues

1. **PyAutoGUI failsafe**: Disabled by default for seamless automation
2. **Windows permissions**: Run as administrator if needed for system automation
3. **Antivirus blocking**: Add the executable to antivirus exceptions

### Performance Tips

- Use higher speed multipliers for faster execution
- Enable compact mode for minimal resource usage
- Close other applications during precise timing requirements

## Development

### Project Structure
```
Tasky/
├── app.py              # Main application
├── build.py            # Build script
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

### Code Organization

- `TaskyApp`: Main application class and UI
- `MacroPlayer`: Threading execution engine  
- `MacroEvent`: Data structure for events

## License

This project is provided as-is for educational and personal use.

## Contributing

Feel free to submit issues and enhancement requests!
=======
# ⚡ Tasky

**Tasky** is a modern automation tool for Windows, inspired by applications like TinyTask, offering advanced features such as a visual timeline editor, custom speed control, and a clean dark mode interface.

---

## ✨ Features

- ▶️ Macro player compatible with InformaalTask files
- 🧾 Visual event timeline editor
- ⚡ Custom speed control (e.g. 100x)
- 🌙 Modern dark mode interface
- 🖱️ Mouse and keyboard automation
- 📂 Open, edit, and save `.txt` recordings
- 🛑 Start / Pause / Resume / Stop controls
- 🔁 Continuous loop mode (toggle)

---

## 🖥️ Interface

_(Screenshots of Tasky in action coming soon)_

---

## ⚙️ Technologies Used

- **Python 3**
- **Tkinter** (GUI framework)
- **PyAutoGUI** (mouse and keyboard automation)
- **Threading** (non-blocking execution)

---

## ▶️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/Tasky.git
cd Tasky
2. Install dependencies
bash

pip install -r requirements.txt
3. Run the application
bash

python app.py
📦 Build Executable (.exe)
bash

pyinstaller --onefile --noconsole app.py
The final executable will be generated in the dist/ folder.

⚠️ Disclaimer
This software performs real mouse and keyboard automation.
Use it carefully and avoid running untrusted scripts.

👤 Author
Pablo Jung
Project developed for educational purposes, learning, and portfolio presentation.

⭐ Project Status
🟢 Actively developed
New features and improvements are planned.
>>>>>>> 8a77b6cdb0de9718ec389c0bb4ff93ca5592077d
