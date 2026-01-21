"""
Macro Player Module
Handles macro execution using QThread
"""

import pyautogui
import time
from typing import List, Optional
from PySide6.QtCore import QThread, Signal, QMutex, QWaitCondition
from logic.macro_parser import MacroEvent

# Disable PyAutoGUI failsafe
pyautogui.FAILSAFE = False


class MacroExecutionThread(QThread):
    """QThread for macro execution"""
    
    # Signals
    status_changed = Signal(str)
    execution_complete = Signal()
    error_occurred = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.events: List[MacroEvent] = []
        self.speed_multiplier = 1.0
        self.continuous_loop = False
        self.is_paused = False
        self.should_stop = False
        
        # Thread synchronization
        self._mutex = QMutex()
        self._pause_condition = QWaitCondition()
    
    def load_events(self, events: List[MacroEvent]):
        """Load macro events for execution"""
        self.events = events
    
    def pause_execution(self):
        """Pause macro execution"""
        self._mutex.lock()
        self.is_paused = True
        self._mutex.unlock()
    
    def resume_execution(self):
        """Resume macro execution"""
        self._mutex.lock()
        self.is_paused = False
        self._pause_condition.wakeAll()
        self._mutex.unlock()
    
    def stop_execution(self):
        """Stop macro execution"""
        self._mutex.lock()
        self.should_stop = True
        self.is_paused = False
        self._pause_condition.wakeAll()
        self._mutex.unlock()
    
    def run(self):
        """Execute the macro events"""
        try:
            self.status_changed.emit("Running")
            
            while not self.should_stop:
                for event in self.events:
                    if self.should_stop:
                        break
                    
                    # Check for pause
                    self._mutex.lock()
                    if self.is_paused:
                        self.status_changed.emit("Paused")
                        self._pause_condition.wait(self._mutex)
                        if self.should_stop:
                            self._mutex.unlock()
                            break
                        self.status_changed.emit("Running")
                    self._mutex.unlock()
                    
                    # Execute the event
                    self._execute_event(event)
                    
                    # Apply delay with speed multiplier
                    if event.delay > 0:
                        adjusted_delay = event.delay / self.speed_multiplier
                        self.msleep(int(adjusted_delay * 1000))
                        if self.should_stop:
                            break
                
                # Check if we should continue looping
                if not self.continuous_loop or self.should_stop:
                    break
            
            if not self.should_stop:
                self.status_changed.emit("Ready")
            
        except Exception as e:
            self.error_occurred.emit(f"Execution error: {str(e)}")
        
        finally:
            self.execution_complete.emit()
    
    def _execute_event(self, event: MacroEvent):
        """Execute a single macro event"""
        try:
            if event.event_type == "MOVE":
                x, y = map(int, event.data.split(','))
                pyautogui.moveTo(x, y)
            
            elif event.event_type == "MOUSE_DOWN":
                button = event.data.lower()
                pyautogui.mouseDown(button=button)
            
            elif event.event_type == "MOUSE_UP":
                button = event.data.lower()
                pyautogui.mouseUp(button=button)
            
            elif event.event_type == "KEY_DOWN":
                pyautogui.keyDown(event.data)
            
            elif event.event_type == "KEY_UP":
                pyautogui.keyUp(event.data)
        
        except Exception as e:
            raise Exception(f"Error executing event {event}: {e}")


class MacroPlayer:
    """High-level interface for macro playback"""
    
    def __init__(self):
        self.execution_thread: Optional[MacroExecutionThread] = None
        self.status = "Ready"
    
    def load_events(self, events: List[MacroEvent]):
        """Load macro events for execution"""
        self.execution_thread = MacroExecutionThread()
        self.execution_thread.load_events(events)
        
        # Connect signals
        self.execution_thread.status_changed.connect(self._on_status_changed)
        self.execution_thread.execution_complete.connect(self._on_execution_complete)
        self.execution_thread.error_occurred.connect(self._on_error)
    
    def start(self):
        """Start macro execution"""
        if self.execution_thread:
            self.execution_thread.start()
    
    def pause(self):
        """Pause macro execution"""
        if self.execution_thread:
            self.execution_thread.pause_execution()
    
    def resume(self):
        """Resume macro execution"""
        if self.execution_thread:
            self.execution_thread.resume_execution()
    
    def stop(self):
        """Stop macro execution"""
        if self.execution_thread:
            self.execution_thread.stop_execution()
            if self.execution_thread.isRunning():
                self.execution_thread.wait(1000)  # Wait up to 1 second
    
    def set_speed(self, speed: float):
        """Set speed multiplier"""
        if self.execution_thread:
            self.execution_thread.speed_multiplier = speed
    
    def set_loop(self, enabled: bool):
        """Set continuous loop mode"""
        if self.execution_thread:
            self.execution_thread.continuous_loop = enabled
    
    def is_running(self) -> bool:
        """Check if execution is running"""
        return self.execution_thread is not None and self.execution_thread.isRunning()
    
    def is_paused(self) -> bool:
        """Check if execution is paused"""
        return self.execution_thread is not None and self.execution_thread.is_paused
    
    def get_status(self) -> str:
        """Get current status"""
        return self.status
    
    def _on_status_changed(self, status: str):
        """Handle status change from thread"""
        self.status = status
    
    def _on_execution_complete(self):
        """Handle execution completion"""
        self.status = "Ready"
    
    def _on_error(self, error_msg: str):
        """Handle execution error"""
        self.status = "Error"
