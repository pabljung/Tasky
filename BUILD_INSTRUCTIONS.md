# Build Instructions for Tasky

## Quick Start

### Method 1: Automated Build (Recommended)
```bash
python build.py
```

### Method 2: Manual Build
```bash
# Install dependencies
pip install -r requirements.txt

# Build executable
pyinstaller --onefile --windowed --name Tasky app.py
```

## Requirements
- Python 3.7+
- Windows OS
- PyAutoGUI
- PyInstaller (for building)

## Output
- Executable: `dist/Tasky.exe` (~13 MB)
- Standalone: No Python installation required
- Portable: Single file, no dependencies

## Testing
1. Run the executable: `dist/Tasky.exe`
2. Load the sample macro: `sample_macro.txt`
3. Test playback controls and features

## Features Verified
- ✅ Custom title bar with gradient header
- ✅ Dark theme with gold/yellow accents  
- ✅ Macro file parsing (InformaalTask format)
- ✅ Threading execution engine
- ✅ Playback controls (Start/Pause/Resume/Stop)
- ✅ Speed multiplier (1x, 2x, 10x, 100x+)
- ✅ Continuous loop mode
- ✅ Compact mode toggle
- ✅ Always on top functionality
- ✅ Timeline display
- ✅ Window dragging
- ✅ Error handling

## File Structure
```
Tasky/
├── app.py              # Main application (1000+ lines)
├── build.py            # Build script
├── requirements.txt    # Dependencies
├── sample_macro.txt    # Example macro file
├── README.md          # User documentation
├── BUILD_INSTRUCTIONS.md # This file
└── dist/
    └── Tasky.exe      # Final executable
```

## Distribution
The `Tasky.exe` file is ready for distribution. Users can:
1. Download the single .exe file
2. Run it directly (no installation needed)
3. Load and play macro files

## Troubleshooting
- If antivirus blocks the executable, add it to exceptions
- For system automation, run as administrator if needed
- PyAutoGUI failsafe is disabled for seamless operation
