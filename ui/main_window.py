"""
Premium Main Window for Tasky
Professional macro automation application with modern UI
"""

import os
from typing import Optional
import sys
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QLineEdit, QListWidget, QFileDialog, QMessageBox,
    QGraphicsDropShadowEffect, QFrame, QScrollArea, QApplication
)
from PySide6.QtCore import Qt, Signal, QTimer, QPropertyAnimation, QEasingCurve, QRect
from PySide6.QtGui import (
    QFont, QPalette, QColor, QPainter, QLinearGradient, QIcon, 
    QPixmap, QPainterPath
)

from logic.macro_parser import MacroEvent, parse_macro_file
from logic.macro_player import MacroPlayer
from ui.toggle_switch import ToggleSwitch


def get_resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class CustomTitleBar(QWidget):
    """Premium custom title bar with gradient header"""
    
    # Signals
    close_clicked = Signal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(70)
        self.parent_window = parent
        self.setObjectName("header")
        self.setup_ui()
        self.setup_dragging()
    
    def setup_ui(self):
        """Setup title bar UI"""
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)
        
        # Left side - Logo, title and status
        left_widget = QWidget()
        left_layout = QHBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(12)
        
        # App icon
        try:
            app_icon = QIcon(get_resource_path("tasky.ico"))
            icon_pixmap = app_icon.pixmap(24, 24)
        except:
            # Fallback to lightning icon if tasky.ico not found
            icon_pixmap = self.create_svg_icon("lightning", 24, 24).pixmap(24, 24)
        
        self.app_icon_label = QLabel()
        self.app_icon_label.setPixmap(icon_pixmap)
        left_layout.addWidget(self.app_icon_label)
        
        # Title and status container
        title_status_widget = QWidget()
        title_status_layout = QVBoxLayout(title_status_widget)
        title_status_layout.setContentsMargins(0, 0, 0, 0)
        title_status_layout.setSpacing(4)
        
        # App title
        self.title_label = QLabel("Tasky")
        self.title_label.setObjectName("titleLabel")
        title_status_layout.addWidget(self.title_label)
        
        # Status indicator container
        status_container = QWidget()
        status_layout = QHBoxLayout(status_container)
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(8)
        
        # Status dot with glow effect
        self.status_indicator = QLabel()
        self.status_indicator.setObjectName("statusIndicator")
        self.status_indicator.setFixedSize(12, 12)
        self.status_indicator.setProperty("state", "ready")
        status_layout.addWidget(self.status_indicator)
        
        # Status text
        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("statusLabel")
        self.status_label.setProperty("state", "ready")
        status_layout.addWidget(self.status_label)
        
        title_status_layout.addWidget(status_container)
        left_layout.addWidget(title_status_widget)
        
        # Right side - Toggle switches and close button
        right_widget = QWidget()
        right_layout = QHBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(12)
        
        # Loop toggle container
        loop_container = QWidget()
        loop_layout = QVBoxLayout(loop_container)
        loop_layout.setContentsMargins(0, 0, 0, 0)
        loop_layout.setSpacing(2)
        loop_layout.setAlignment(Qt.AlignCenter)
        
        self.loop_toggle = ToggleSwitch()
        self.loop_toggle.setToolTip("Enable continuous loop playback")
        loop_layout.addWidget(self.loop_toggle)
        
        loop_label = QLabel("Loop")
        loop_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 10px;
                font-weight: 600;
            }
        """)
        loop_label.setAlignment(Qt.AlignCenter)
        loop_layout.addWidget(loop_label)
        
        loop_desc = QLabel("Repeat macro")
        loop_desc.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.5);
                font-size: 8px;
                font-weight: 400;
            }
        """)
        loop_desc.setAlignment(Qt.AlignCenter)
        loop_layout.addWidget(loop_desc)
        
        right_layout.addWidget(loop_container)
        
        # Always on top toggle container
        ontop_container = QWidget()
        ontop_layout = QVBoxLayout(ontop_container)
        ontop_layout.setContentsMargins(0, 0, 0, 0)
        ontop_layout.setSpacing(2)
        ontop_layout.setAlignment(Qt.AlignCenter)
        
        self.ontop_toggle = ToggleSwitch()
        self.ontop_toggle.setToolTip("Keep window always on top")
        ontop_layout.addWidget(self.ontop_toggle)
        
        ontop_label = QLabel("Top")
        ontop_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 10px;
                font-weight: 600;
            }
        """)
        ontop_label.setAlignment(Qt.AlignCenter)
        ontop_layout.addWidget(ontop_label)
        
        ontop_desc = QLabel("Stay above")
        ontop_desc.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.5);
                font-size: 8px;
                font-weight: 400;
            }
        """)
        ontop_desc.setAlignment(Qt.AlignCenter)
        ontop_layout.addWidget(ontop_desc)
        
        right_layout.addWidget(ontop_container)
        
        # Compact mode toggle container
        compact_container = QWidget()
        compact_layout = QVBoxLayout(compact_container)
        compact_layout.setContentsMargins(0, 0, 0, 0)
        compact_layout.setSpacing(2)
        compact_layout.setAlignment(Qt.AlignCenter)
        
        self.compact_toggle = ToggleSwitch()
        self.compact_toggle.setToolTip("Switch to compact mode")
        compact_layout.addWidget(self.compact_toggle)
        
        compact_label = QLabel("Compact")
        compact_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 10px;
                font-weight: 600;
            }
        """)
        compact_label.setAlignment(Qt.AlignCenter)
        compact_layout.addWidget(compact_label)
        
        compact_desc = QLabel("Minimal view")
        compact_desc.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.5);
                font-size: 8px;
                font-weight: 400;
            }
        """)
        compact_desc.setAlignment(Qt.AlignCenter)
        compact_layout.addWidget(compact_desc)
        
        right_layout.addWidget(compact_container)
        
        # Close button
        self.close_btn = QPushButton()
        self.close_btn.setObjectName("closeButton")
        self.close_btn.setIcon(self.create_svg_icon("close", 16, 16))
        self.close_btn.setToolTip("Close")
        self.close_btn.clicked.connect(self.close_clicked.emit)
        right_layout.addWidget(self.close_btn)
        
        layout.addWidget(left_widget)
        layout.addStretch()
        layout.addWidget(right_widget)
    
    def create_svg_icon(self, icon_name: str, width: int, height: int) -> QIcon:
        """Create an SVG icon"""
        # For now, create simple text-based icons
        # In production, load actual SVG files
        
        icon_map = {
            "lightning": "⚡",
            "close": "✕",
            "play": "▶",
            "pause": "⏸",
            "stop": "⏹"
        }
        
        text = icon_map.get(icon_name, "?")
        
        # Create pixmap with text
        pixmap = QPixmap(width, height)
        pixmap.fill(Qt.transparent)
        
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Set font and color
        font = QFont("Arial", width // 2, QFont.Bold)
        painter.setFont(font)
        
        if icon_name == "lightning":
            painter.setPen(QColor("#ffd700"))
        else:
            painter.setPen(QColor("#ffffff"))
        
        # Draw text centered
        painter.drawText(pixmap.rect(), Qt.AlignCenter, text)
        painter.end()
        
        return QIcon(pixmap)
    
    def setup_dragging(self):
        """Setup window dragging"""
        self.drag_start_pos = None
    
    def mousePressEvent(self, event):
        """Handle mouse press for dragging"""
        if event.button() == Qt.LeftButton:
            self.drag_start_pos = event.globalPosition().toPoint() - self.parent_window.frameGeometry().topLeft()
    
    def mouseMoveEvent(self, event):
        """Handle mouse move for dragging"""
        if event.buttons() == Qt.LeftButton and self.drag_start_pos:
            self.parent_window.move(event.globalPosition().toPoint() - self.drag_start_pos)
    
    def update_status(self, status: str):
        """Update status display"""
        self.status_label.setText(status.capitalize())
        self.status_label.setProperty("state", status.lower())
        self.status_indicator.setProperty("state", status.lower())
        
        # Repaint to apply new styles
        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)
        self.status_indicator.style().unpolish(self.status_indicator)
        self.status_indicator.style().polish(self.status_indicator)


class MainWindow(QMainWindow):
    """Premium main application window"""
    
    def __init__(self):
        super().__init__()
        
        # Window setup
        self.setObjectName("mainWindow")
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.resize(950, 680)
        
        # Application state
        self.compact_mode = False
        self.macro_events: list[MacroEvent] = []
        
        # Initialize macro player
        self.player = MacroPlayer()
        
        # Setup UI
        self.setup_ui()
        self.apply_theme()
        self.setup_drop_shadow()
        self.setup_player_connections()
        
        # Center window
        self.center_window()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main widget
        self.main_widget = QWidget()
        self.setCentralWidget(self.main_widget)
        
        # Main layout
        self.main_layout = QVBoxLayout(self.main_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Custom title bar
        self.title_bar = CustomTitleBar(self)
        self.title_bar.close_clicked.connect(self.close)
        self.main_layout.addWidget(self.title_bar)
        
        # Content area
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(20, 20, 20, 20)
        self.content_layout.setSpacing(20)
        self.main_layout.addWidget(self.content_widget)
        
        # Create main views
        self.create_main_view()
        self.create_compact_view()
        
        # Show main view by default
        self.show_main_view()
        
        # Connect title bar toggles
        self.title_bar.loop_toggle.toggled.connect(self.toggle_loop)
        self.title_bar.ontop_toggle.toggled.connect(self.toggle_always_on_top)
        self.title_bar.compact_toggle.toggled.connect(self.toggle_compact_mode)
    
    def create_main_view(self):
        """Create the main view with timeline and controls"""
        self.main_view = QWidget()
        main_layout = QHBoxLayout(self.main_view)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(20)
        
        # Left side - Timeline
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(12)
        
        # Timeline section
        timeline_title = QLabel("Macro Timeline")
        timeline_title.setProperty("class", "section-title")
        left_layout.addWidget(timeline_title)
        
        # Timeline container
        self.timeline_container = QWidget()
        self.timeline_container.setObjectName("timeline")
        timeline_container_layout = QVBoxLayout(self.timeline_container)
        timeline_container_layout.setContentsMargins(0, 0, 0, 0)
        
        # Timeline list
        self.timeline_list = QListWidget()
        self.timeline_list.setFont(QFont("Consolas", 10))
        self.timeline_list.setObjectName("timelineList")
        
        timeline_container_layout.addWidget(self.timeline_list)
        
        left_layout.addWidget(self.timeline_container)
        
        # Right side - Controls
        right_widget = QWidget()
        right_widget.setFixedWidth(280)
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(16)
        
        # Control buttons section
        controls_title = QLabel("Playback Controls")
        controls_title.setProperty("class", "section-title")
        right_layout.addWidget(controls_title)
        
        # Control buttons
        self.create_control_buttons(right_layout)
        
        # Speed control section
        speed_title = QLabel("Speed Control")
        speed_title.setProperty("class", "section-title")
        right_layout.addWidget(speed_title)
        
        self.create_speed_control(right_layout)
        
        # File operations section
        file_title = QLabel("File Operations")
        file_title.setProperty("class", "section-title")
        right_layout.addWidget(file_title)
        
        self.create_file_operations(right_layout)
        
        right_layout.addStretch()
        
        main_layout.addWidget(left_widget, 1)
        main_layout.addWidget(right_widget, 0)
    
    def create_control_buttons(self, layout):
        """Create premium playback control buttons"""
        # Start button
        self.start_btn = QPushButton("Start")
        self.start_btn.setProperty("class", "control")
        self.start_btn.setProperty("action", "start")
        self.start_btn.setToolTip("Start macro execution (Ctrl+S)")
        self.start_btn.clicked.connect(self.start_macro)
        layout.addWidget(self.start_btn)
        
        # Pause button
        self.pause_btn = QPushButton("Pause")
        self.pause_btn.setProperty("class", "control")
        self.pause_btn.setProperty("action", "pause")
        self.pause_btn.setToolTip("Pause macro execution (Ctrl+P)")
        self.pause_btn.clicked.connect(self.pause_macro)
        self.pause_btn.setEnabled(False)
        layout.addWidget(self.pause_btn)
        
        # Resume button
        self.resume_btn = QPushButton("Resume")
        self.resume_btn.setProperty("class", "control")
        self.resume_btn.setProperty("action", "resume")
        self.resume_btn.setToolTip("Resume paused execution (Ctrl+R)")
        self.resume_btn.clicked.connect(self.resume_macro)
        self.resume_btn.setEnabled(False)
        layout.addWidget(self.resume_btn)
        
        # Stop button
        self.stop_btn = QPushButton("Stop")
        self.stop_btn.setProperty("class", "control")
        self.stop_btn.setProperty("action", "stop")
        self.stop_btn.setToolTip("Stop macro execution (Ctrl+T)")
        self.stop_btn.clicked.connect(self.stop_macro)
        self.stop_btn.setEnabled(False)
        layout.addWidget(self.stop_btn)
    
    def create_speed_control(self, layout):
        """Create premium speed control"""
        # Speed input container
        speed_container = QWidget()
        speed_layout = QVBoxLayout(speed_container)
        speed_layout.setContentsMargins(0, 0, 0, 0)
        speed_layout.setSpacing(8)
        
        # Speed input
        self.speed_input = QLineEdit("1.0")
        self.speed_input.setPlaceholderText("Speed multiplier (1.0, 2.0, 10.0...)")
        self.speed_input.setToolTip("Enter speed multiplier (1.0 = normal, 2.0 = 2x faster)")
        speed_layout.addWidget(self.speed_input)
        
        # Apply speed button
        self.apply_speed_btn = QPushButton("Apply Speed")
        self.apply_speed_btn.setProperty("class", "primary")
        self.apply_speed_btn.setToolTip("Apply the speed multiplier to macro execution")
        self.apply_speed_btn.clicked.connect(self.apply_speed)
        speed_layout.addWidget(self.apply_speed_btn)
        
        layout.addWidget(speed_container)
    
    def create_file_operations(self, layout):
        """Create premium file operation buttons"""
        # Load macro button
        self.load_btn = QPushButton("Load Macro File")
        self.load_btn.setProperty("class", "primary")
        self.load_btn.setToolTip("Load a macro file from disk (Ctrl+O)")
        self.load_btn.clicked.connect(self.load_macro_file)
        layout.addWidget(self.load_btn)
        
        # Clear timeline button
        self.clear_btn = QPushButton("Clear Timeline")
        self.clear_btn.setToolTip("Clear the current timeline and events")
        self.clear_btn.clicked.connect(self.clear_timeline)
        layout.addWidget(self.clear_btn)
    
    def create_compact_view(self):
        """Create the compact view"""
        self.compact_view = QWidget()
        self.compact_view.setObjectName("compactView")
        
        compact_layout = QVBoxLayout(self.compact_view)
        compact_layout.setContentsMargins(20, 20, 20, 20)
        compact_layout.setSpacing(16)
        
        # Compact control buttons
        controls_widget = QWidget()
        controls_layout = QHBoxLayout(controls_widget)
        controls_layout.setContentsMargins(0, 0, 0, 0)
        controls_layout.setSpacing(12)
        
        # Start button
        self.compact_start_btn = QPushButton(" Play")
        self.compact_start_btn.setProperty("class", "compact-control")
        self.compact_start_btn.setProperty("action", "start")
        self.compact_start_btn.setIcon(self.title_bar.create_svg_icon("play", 16, 16))
        self.compact_start_btn.clicked.connect(self.start_macro)
        self.compact_start_btn.setToolTip("Start macro execution")
        controls_layout.addWidget(self.compact_start_btn)
        
        # Pause button
        self.compact_pause_btn = QPushButton(" Pause")
        self.compact_pause_btn.setProperty("class", "compact-control")
        self.compact_pause_btn.setProperty("action", "pause")
        self.compact_pause_btn.setIcon(self.title_bar.create_svg_icon("pause", 16, 16))
        self.compact_pause_btn.clicked.connect(self.pause_macro)
        self.compact_pause_btn.setEnabled(False)
        self.compact_pause_btn.setToolTip("Pause macro execution")
        controls_layout.addWidget(self.compact_pause_btn)
        
        # Stop button
        self.compact_stop_btn = QPushButton(" Stop")
        self.compact_stop_btn.setProperty("class", "compact-control")
        self.compact_stop_btn.setProperty("action", "stop")
        self.compact_stop_btn.setIcon(self.title_bar.create_svg_icon("stop", 16, 16))
        self.compact_stop_btn.clicked.connect(self.stop_macro)
        self.compact_stop_btn.setEnabled(False)
        self.compact_stop_btn.setToolTip("Stop macro execution")
        controls_layout.addWidget(self.compact_stop_btn)
        
        compact_layout.addWidget(controls_widget)
        compact_layout.addStretch()
    
    def show_main_view(self):
        """Show the main view"""
        self.compact_view.hide()
        self.main_view.show()
        self.content_layout.addWidget(self.main_view)
        
        # Animate window resize
        self.animate_window_resize(950, 680)
    
    def show_compact_view(self):
        """Show the compact view"""
        self.main_view.hide()
        self.compact_view.show()
        self.content_layout.addWidget(self.compact_view)
        
        # Animate window resize
        self.animate_window_resize(400, 180)
    
    def animate_window_resize(self, width: int, height: int):
        """Animate window resizing"""
        self.animation = QPropertyAnimation(self, b"geometry", self)
        self.animation.setDuration(300)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        
        current_rect = self.geometry()
        new_rect = QRect(
            current_rect.x() + (current_rect.width() - width) // 2,
            current_rect.y() + (current_rect.height() - height) // 2,
            width,
            height
        )
        
        self.animation.setStartValue(current_rect)
        self.animation.setEndValue(new_rect)
        self.animation.start()
    
    def apply_theme(self):
        """Apply the premium theme"""
        # Load premium QSS theme
        theme_path = get_resource_path(os.path.join("ui", "theme.premium.qss"))
        if os.path.exists(theme_path):
            with open(theme_path, 'r', encoding='utf-8') as f:
                self.setStyleSheet(f.read())
        
        # Set modern font with fallbacks
        font = QFont("Inter", 12)
        if not font.exactMatch():
            font = QFont("Segoe UI Variable", 12)
        if not font.exactMatch():
            font = QFont("Poppins", 12)
        if not font.exactMatch():
            font = QFont("Segoe UI", 12)
        if not font.exactMatch():
            font = QFont("Arial", 12)
        
        QApplication.instance().setFont(font)
    
    def setup_drop_shadow(self):
        """Setup premium drop shadow effect"""
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(30)
        shadow.setXOffset(0)
        shadow.setYOffset(8)
        shadow.setColor(QColor(0, 0, 0, 100))
        
        self.main_widget.setGraphicsEffect(shadow)
    
    def setup_player_connections(self):
        """Setup signal/slot connections for macro player"""
        # Will be connected when events are loaded
        pass
    
    def center_window(self):
        """Center the window on the screen"""
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
    
    def load_macro_file(self):
        """Load a macro file from disk"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Macro File",
            "",
            "Text files (*.txt);;All files (*.*)"
        )
        
        if not file_path:
            return
        
        try:
            self.macro_events = parse_macro_file(file_path)
            self.update_timeline()
            self.player.load_events(self.macro_events)
            
            # Reconnect signals for new player instance
            if self.player.execution_thread:
                self.player.execution_thread.status_changed.connect(self.update_status)
                self.player.execution_thread.execution_complete.connect(self.on_execution_complete)
                self.player.execution_thread.error_occurred.connect(self.on_error)
            
            QMessageBox.information(self, "Success", f"Loaded {len(self.macro_events)} events from {os.path.basename(file_path)}")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load macro file:\n{str(e)}")
    
    def update_timeline(self):
        """Update the timeline display"""
        self.timeline_list.clear()
        
        if not self.macro_events:
            # Add placeholder item
            placeholder = self.timeline_list.addItem("No macro events loaded.\nLoad a macro file to see events here.")
            placeholder.setFlags(Qt.NoItemFlags)
            placeholder.setForeground(QColor(128, 128, 128))
        else:
            for i, event in enumerate(self.macro_events):
                self.timeline_list.addItem(f"{i+1:3d}. {event}")
    
    def clear_timeline(self):
        """Clear the timeline and loaded events"""
        self.macro_events.clear()
        self.update_timeline()
        self.player.load_events([])
    
    def start_macro(self):
        """Start macro execution"""
        if not self.macro_events:
            QMessageBox.warning(self, "Warning", "No macro loaded. Please load a macro file first.")
            return
        
        self.update_playback_buttons(True)
        self.player.set_loop(self.title_bar.loop_toggle.isChecked())
        self.player.start()
        self.update_status("running")
    
    def pause_macro(self):
        """Pause macro execution"""
        self.player.pause()
        self.update_playback_buttons(paused=True)
        self.update_status("paused")
    
    def resume_macro(self):
        """Resume macro execution"""
        self.player.resume()
        self.update_playback_buttons(True)
        self.update_status("running")
    
    def stop_macro(self):
        """Stop macro execution"""
        self.player.stop()
        self.update_playback_buttons(False)
        self.update_status("stopped")
    
    def update_playback_buttons(self, running: bool, paused: bool = False):
        """Update the state of playback buttons"""
        # Main view buttons
        self.start_btn.setEnabled(not running)
        self.pause_btn.setEnabled(running and not paused)
        self.resume_btn.setEnabled(paused)
        self.stop_btn.setEnabled(running)
        
        # Compact view buttons
        self.compact_start_btn.setEnabled(not running)
        self.compact_pause_btn.setEnabled(running and not paused)
        self.compact_stop_btn.setEnabled(running)
    
    def apply_speed(self):
        """Apply the speed multiplier"""
        try:
            speed = float(self.speed_input.text())
            if speed <= 0:
                raise ValueError("Speed must be greater than 0")
            
            self.player.set_speed(speed)
            QMessageBox.information(self, "Success", f"Speed multiplier set to {speed}x")
        
        except ValueError as e:
            QMessageBox.critical(self, "Error", f"Invalid speed value:\n{str(e)}")
    
    def toggle_loop(self, checked: bool):
        """Toggle continuous loop mode"""
        self.player.set_loop(checked)
    
    def toggle_always_on_top(self, checked: bool):
        """Toggle always on top mode"""
        flags = self.windowFlags()
        if checked:
            self.setWindowFlags(flags | Qt.WindowStaysOnTopHint)
        else:
            self.setWindowFlags(flags & ~Qt.WindowStaysOnTopHint)
        self.show()
    
    def toggle_compact_mode(self, checked: bool):
        """Toggle compact mode"""
        self.compact_mode = checked
        
        if self.compact_mode:
            self.show_compact_view()
        else:
            self.show_main_view()
    
    def update_status(self, status: str):
        """Update the status display"""
        self.title_bar.update_status(status)
    
    def on_execution_complete(self):
        """Handle execution completion"""
        self.update_status("ready")
        self.update_playback_buttons(False)
    
    def on_error(self, error_msg: str):
        """Handle execution error"""
        QMessageBox.critical(self, "Error", error_msg)
        self.update_status("error")
        self.update_playback_buttons(False)
