from pathlib import Path
from threading import Event, Thread
from queue import Queue, Empty
from pynput import mouse, keyboard
import tkinter as tk
from tkinter import scrolledtext

# res (px)
WIDTH, HEIGHT = 1920, 1080
OUT_FILE = Path("clicks.txt")

OUT_FILE.touch(exist_ok=True)

stop_event = Event()
listener_thread = None
ui_queue: Queue[str] = Queue()

def write_click(x: int, y: int):
    line = f"{x}x{y}\n"
    with OUT_FILE.open("a", encoding="utf-8") as f:
        f.write(line)
    ui_queue.put(line.strip())

def on_click(x, y, button, pressed):
    if stop_event.is_set():
        return False
    if pressed and button == mouse.Button.left:
        xi, yi = int(round(x)), int(round(y))
        if 0 <= xi < WIDTH and 0 <= yi < HEIGHT:
            write_click(xi, yi)
    return None

def on_key_press(key):
    if key == keyboard.Key.esc:
        stop_event.set()
        return False
    return None

def run_listeners():
    with keyboard.Listener(on_press=on_key_press) as k_listener, \
         mouse.Listener(on_click=on_click) as m_listener:
        k_listener.join()
        stop_event.set()
        m_listener.stop()
        m_listener.join()

def start_logging():
    global listener_thread
    if listener_thread is not None and listener_thread.is_alive():
        return
    stop_event.clear()
    listener_thread = Thread(target=run_listeners, daemon=True)
    listener_thread.start()

def stop_logging():
    stop_event.set()

def update_log_display():
    try:
        while True:
            log_entry = ui_queue.get_nowait()
            log_display.configure(state='normal')
            log_display.insert(tk.END, log_entry + '\n')
            log_display.configure(state='disabled')
            log_display.yview(tk.END)
    except Empty:
        pass
    root.after(50, update_log_display)

def on_start_button_click():
    start_logging()

def on_stop_button_click():
    stop_logging()

def on_close():
    stop_logging()
    root.destroy()

def create_ui():
    global log_display, root
    root = tk.Tk()
    root.title("Mouse Click Logger")

    start_button = tk.Button(root, text="Start Logging", command=on_start_button_click)
    start_button.pack(pady=5)

    stop_button = tk.Button(root, text="Stop Logging", command=on_stop_button_click)
    stop_button.pack(pady=5)

    log_display = scrolledtext.ScrolledText(root, width=40, height=10, state='disabled')
    log_display.pack(pady=10)

    root.protocol("WM_DELETE_WINDOW", on_close)

    update_log_display()
    root.mainloop()

if __name__ == "__main__":
    create_ui()
