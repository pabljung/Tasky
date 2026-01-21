<<<<<<< HEAD
#!/usr/bin/env python3
"""
Tasky - Premium Macro Automation Application
Professional desktop application with modern PySide6 UI
"""

import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from ui.main_window import MainWindow


def main():
    """Main entry point for Tasky"""
    # Enable high DPI scaling
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    # Create application
    app = QApplication(sys.argv)
    app.setApplicationName("Tasky")
    app.setApplicationVersion("2.0")
    app.setOrganizationName("Tasky")
    
    # Set application style
    app.setStyle("Fusion")
    
    # Create and show main window
    window = MainWindow()
    window.show()
    
    # Run the application
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
=======
import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import time
import pyautogui

# ================= CONFIG =================
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.003

continuous_loop = False
current_lang = "en"
paused = False
stopped = False
speed = 1.0
current_file = None
events = []

BG = "#121212"
CARD = "#1e1e1e"
BTN = "#2b2b2b"
BTN_HOVER = "#3a3a3a"
TXT = "#ffffff"
ACCENT = "#4da6ff"

LANG = {
    "en": {
        "start": "Start",
        "pause": "Pause",
        "resume": "Resume",
        "stop": "Stop",
        "open": "Open File",
        "save": "Save",
        "loop": "Continuous Loop",
        "speed": "Speed",
        "ready": "Ready",
        "running": "Running",
        "paused": "Paused",
        "stopped": "Stopped",
        "done": "Finished"
    },
    "pt": {
        "start": "Iniciar",
        "pause": "Pausar",
        "resume": "Continuar",
        "stop": "Parar",
        "open": "Abrir Arquivo",
        "save": "Salvar",
        "loop": "Loop Contínuo",
        "speed": "Velocidade",
        "ready": "Pronto",
        "running": "Executando",
        "paused": "Pausado",
        "stopped": "Parado",
        "done": "Finalizado"
    }
}

def t(key):
    return LANG[current_lang][key]


# ================= PLAYER =================
def play():
    global paused, stopped, continuous_loop

    status.set(t("running"))

    while True:
        for e in events:
            if stopped:
                status.set(t("stopped"))
                return

            while paused:
                time.sleep(0.05)

            time.sleep((e["delay"] / 1000) / speed)

            try:
                tpe, data = e["type"], e["data"]

                if tpe == "MOVE":
                    x, y = map(int, data.split(","))
                    pyautogui.moveTo(x, y, duration=0)

                elif tpe == "MOUSE_DOWN":
                    pyautogui.mouseDown(button=data.lower())

                elif tpe == "MOUSE_UP":
                    pyautogui.mouseUp(button=data.lower())

                elif tpe == "KEY_DOWN":
                    pyautogui.keyDown(data)

                elif tpe == "KEY_UP":
                    pyautogui.keyUp(data)
            except:
                pass

        if not continuous_loop:
            break

    status.set(t("done"))


# ================= FILE =================
def open_file():
    global current_file, events
    f = filedialog.askopenfilename(filetypes=[("TXT", "*.txt")])
    if not f:
        return

    current_file = f
    events = []

    with open(f, "r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            if line.startswith("#") or not line.strip():
                continue
            tpe, d, data = line.strip().split("|")
            events.append({"type": tpe, "delay": int(d), "data": data})

    refresh()
    status.set(t("ready"))


def save_file():
    if not current_file:
        return

    with open(current_file, "w", encoding="utf-8") as f:
        f.write("# Tasky Recording File\n")
        for e in events:
            f.write(f"{e['type']}|{e['delay']}|{e['data']}\n")

    messagebox.showinfo("Tasky", t("save"))


# ================= UI LOGIC =================
def refresh():
    listbox.delete(0, tk.END)
    for i, e in enumerate(events):
        listbox.insert(
            tk.END,
            f"{i:04d}  {e['type']}  {e['delay']}ms  {e['data']}"
        )


def start():
    global paused, stopped
    paused = False
    stopped = False
    threading.Thread(target=play, daemon=True).start()


def pause():
    global paused
    paused = True
    status.set(t("paused"))


def resume():
    global paused
    paused = False
    status.set(t("running"))


def stop():
    global stopped
    stopped = True
    status.set(t("stopped"))


def set_speed():
    global speed
    try:
        speed = float(speed_entry.get())
        speed_label.config(text=f"{speed}x")
    except:
        pass


# ================= LOOP TOGGLE =================

def toggle_loop():
    global continuous_loop
    continuous_loop = loop_var.get()


# ================= UI =================
root = tk.Tk()
root.iconbitmap("tasky.ico")
root.title("Tasky")
root.geometry("900x520")
root.configure(bg=BG)
loop_var = tk.BooleanVar(master=root, value=False)

status = tk.StringVar(value=t("ready"))

# Header
header = tk.Frame(root, bg=BG)
header.pack(fill="x", pady=10)

tk.Label(
    header,
    text="Tasky",
    font=("Segoe UI", 20, "bold"),
    bg=BG,
    fg=TXT
).pack()

tk.Label(
    header,
    textvariable=status,
    bg=BG,
    fg=ACCENT
).pack()

# Body
body = tk.Frame(root, bg=BG)
body.pack(fill="both", expand=True, padx=15, pady=10)

# Timeline
listbox = tk.Listbox(
    body,
    bg=CARD,
    fg=TXT,
    selectbackground=ACCENT,
    relief="flat",
    font=("Consolas", 10)
)
listbox.pack(side="left", fill="both", expand=True)

# Side panel
panel = tk.Frame(body, bg=CARD, width=220)
panel.pack(side="right", fill="y", padx=10)


def btn(text, cmd):
    b = tk.Button(
        panel,
        text=text,
        command=cmd,
        bg=BTN,
        fg=TXT,
        relief="flat",
        height=2
    )
    b.pack(fill="x", pady=4)
    b.bind("<Enter>", lambda e: b.config(bg=BTN_HOVER))
    b.bind("<Leave>", lambda e: b.config(bg=BTN))
    return b


btn(t("open"), open_file)
btn(t("start"), start)
btn(t("pause"), pause)
btn(t("resume"), resume)
btn(t("stop"), stop)
btn(t("save"), save_file)

# Loop toggle
tk.Checkbutton(
    panel,
    text=t("loop"),
    variable=loop_var,
    command=toggle_loop,
    bg=CARD,
    fg=TXT,
    selectcolor=CARD,
    activebackground=CARD
).pack(anchor="w", pady=8)

# Speed
tk.Label(panel, text=t("speed"), bg=CARD, fg=TXT).pack(pady=(10, 2))
speed_entry = tk.Entry(panel, justify="center", bg=BTN, fg=TXT, relief="flat")
speed_entry.insert(0, "1")
speed_entry.pack(fill="x")

btn("⚡ Apply Speed", set_speed)
speed_label = tk.Label(panel, text="1x", bg=CARD, fg=ACCENT)
speed_label.pack()

root.mainloop()
>>>>>>> 8a77b6cdb0de9718ec389c0bb4ff93ca5592077d
