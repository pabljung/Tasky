import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import time
import pyautogui

# ================= CONFIG =================
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.003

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

# ================= PLAYER =================
def play():
    global paused, stopped
    status.set("Rodando")

    for e in events:
        if stopped:
            status.set("Parado")
            return

        while paused:
            time.sleep(0.05)

        time.sleep((e["delay"] / 1000) / speed)

        try:
            t, d = e["type"], e["data"]

            if t == "MOVE":
                x, y = map(int, d.split(","))
                pyautogui.moveTo(x, y, duration=0)

            elif t == "MOUSE_DOWN":
                pyautogui.mouseDown(button=d.lower())

            elif t == "MOUSE_UP":
                pyautogui.mouseUp(button=d.lower())

            elif t == "KEY_DOWN":
                pyautogui.keyDown(d)

            elif t == "KEY_UP":
                pyautogui.keyUp(d)
        except:
            pass

    status.set("Finalizado")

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
            t, d, data = line.strip().split("|")
            events.append({"type": t, "delay": int(d), "data": data})

    refresh()
    status.set("Pronto")

def save_file():
    if not current_file:
        return

    with open(current_file, "w", encoding="utf-8") as f:
        f.write("# InformaalTask Recording File\n")
        for e in events:
            f.write(f"{e['type']}|{e['delay']}|{e['data']}\n")

    messagebox.showinfo("Salvo", "Arquivo salvo com sucesso")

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
    status.set("Pausado")

def resume():
    global paused
    paused = False
    status.set("Rodando")

def stop():
    global stopped
    stopped = True
    status.set("Parado")

def set_speed():
    global speed
    try:
        speed = float(speed_entry.get())
        speed_label.config(text=f"{speed}x")
    except:
        pass

# ================= UI =================
root = tk.Tk()
root.title("InformaalTask PRO")
root.geometry("900x520")
root.configure(bg=BG)

status = tk.StringVar(value="Parado")

# Header
header = tk.Frame(root, bg=BG)
header.pack(fill="x", pady=10)

tk.Label(
    header,
    text="InformaalTask PRO",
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

btn("📂 Abrir", open_file)
btn("▶ Start", start)
btn("⏸ Pause", pause)
btn("▶ Resume", resume)
btn("⛔ Stop", stop)
btn("💾 Salvar", save_file)

tk.Label(panel, text="Speed", bg=CARD, fg=TXT).pack(pady=(10, 2))
speed_entry = tk.Entry(panel, justify="center", bg=BTN, fg=TXT, relief="flat")
speed_entry.insert(0, "1")
speed_entry.pack(fill="x")

btn("⚡ Aplicar Speed", set_speed)
speed_label = tk.Label(panel, text="1x", bg=CARD, fg=ACCENT)
speed_label.pack()

root.mainloop()
