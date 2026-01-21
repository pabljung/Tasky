"""
Macro Parser Module
Handles parsing of InformaalTask-style macro files
"""

import os
from typing import List


class MacroEvent:
    """Represents a single macro event"""
    
    def __init__(self, event_type: str, delay: float, data: str):
        self.event_type = event_type
        self.delay = delay
        self.data = data
    
    def __str__(self):
        return f"{self.event_type} | {self.delay:.3f}s | {self.data}"


def parse_macro_file(file_path: str) -> List[MacroEvent]:
    """Parse an InformaalTask-style macro file"""
    events = []
    
    with open(file_path, 'r', encoding='utf-8') as file:
        for line_num, line in enumerate(file, 1):
            line = line.strip()
            
            # Skip comments and empty lines
            if not line or line.startswith('#'):
                continue
            
            # Parse event line: TYPE|DELAY|DATA
            parts = line.split('|')
            if len(parts) != 3:
                raise ValueError(f"Invalid format at line {line_num}: {line}")
            
            event_type = parts[0].strip()
            try:
                delay = float(parts[1].strip())
            except ValueError:
                raise ValueError(f"Invalid delay at line {line_num}: {parts[1]}")
            
            data = parts[2].strip()
            
            # Validate event type
            valid_types = ["MOVE", "MOUSE_DOWN", "MOUSE_UP", "KEY_DOWN", "KEY_UP"]
            if event_type not in valid_types:
                raise ValueError(f"Invalid event type at line {line_num}: {event_type}")
            
            events.append(MacroEvent(event_type, delay, data))
    
    return events
