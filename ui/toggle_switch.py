"""
Custom Toggle Switch Widget
Premium modern toggle switch for Tasky
"""

from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, Signal, QPropertyAnimation, QEasingCurve, QRect
from PySide6.QtGui import QPainter, QColor, QBrush


class ToggleSwitch(QWidget):
    """Custom toggle switch with modern styling"""
    
    # Signal emitted when toggle state changes
    toggled = Signal(bool)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(44, 24)
        
        # State
        self._checked = False
        
        # Animation
        self._animation = QPropertyAnimation(self, b"handle_position", self)
        self._animation.setDuration(300)
        self._animation.setEasingCurve(QEasingCurve.OutCubic)
        
        # Handle position property for animation
        self._handle_position = 2
        
        # Enable hover effects
        self.setMouseTracking(True)
    
    def sizeHint(self):
        return self.size()
    
    def isChecked(self) -> bool:
        """Get toggle state"""
        return self._checked
    
    def setChecked(self, checked: bool):
        """Set toggle state"""
        if self._checked != checked:
            self._checked = checked
            self._animate_handle()
            self.toggled.emit(checked)
            self.update()
    
    def mousePressEvent(self, event):
        """Handle mouse press"""
        if event.button() == Qt.LeftButton:
            self.setChecked(not self._checked)
    
    def paintEvent(self, event):
        """Paint the toggle switch"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Track background
        if self._checked:
            # Gold gradient when checked
            gradient = QBrush(QColor(255, 215, 0))
            painter.setBrush(gradient)
            painter.setPen(QColor(255, 215, 0, 100))
        else:
            # Dark when unchecked
            painter.setBrush(QColor(255, 255, 255, 20))
            painter.setPen(QColor(255, 255, 255, 50))
        
        painter.drawRoundedRect(self.rect(), 12, 12)
        
        # Handle
        handle_rect = QRect(self._handle_position, 2, 20, 20)
        painter.setBrush(QColor(255, 255, 255))
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(handle_rect, 10, 10)
    
    def _animate_handle(self):
        """Animate handle movement"""
        target_pos = 22 if self._checked else 2
        self._animation.setStartValue(self._handle_position)
        self._animation.setEndValue(target_pos)
        self._animation.start()
    
    def get_handle_position(self) -> int:
        """Get current handle position (for animation)"""
        return self._handle_position
    
    def set_handle_position(self, position: int):
        """Set handle position (for animation)"""
        self._handle_position = position
        self.update()
    
    # Property for animation
    handle_position = property(get_handle_position, set_handle_position)
