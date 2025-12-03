import time
from typing import List, Tuple

import pyautogui

# ---- NUSTATYMAI, NES DAUG DALYKŲ KITOJE SISTEMOJE GREIČIAUSIAI SKIRIASI ----
DELAY_BETWEEN_CLICKS = 0.12   # 100-150 delay tarp paspaudimų
MOVE_DURATION = 0.05          # judėjimo greitis
BUTTON = 'left'               # pradžia
COUNTDOWN = 3                 # timeris prieš pradžią
# ----------------------------------------------------------------------------

RAW_COORDS = open("clicks.txt", encoding="utf-8").read()

def parse_coords(raw: str) -> List[Tuple[int, int]]:
    coords = []
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        if "x" not in line:
            raise ValueError(f'Invalid coord "{line}". Expected "XxY".')
        xs, ys = line.split("x", 1)
        x = int(xs.strip())
        y = int(ys.strip())
        coords.append((x, y))
    return coords

def clamp_to_screen(x: int, y: int) -> Tuple[int, int]:
    sw, sh = pyautogui.size()  # priklausomai nuo vartotojo res
    x = max(0, min(sw - 1, x))
    y = max(0, min(sh - 1, y))
    return x, y

def main():
    pyautogui.PAUSE = 0
    pyautogui.FAILSAFE = False

    coords = parse_coords(RAW_COORDS)

    print(f"Detected {len(coords)} points. Starting in {COUNTDOWN}s...")
    for i in range(COUNTDOWN, 0, -1):
        print(i, "...")
        time.sleep(1)

    for idx, (x, y) in enumerate(coords, start=1):
        x, y = clamp_to_screen(x, y)
        print(f"[{idx}/{len(coords)}] Moving to ({x},{y}) and clicking.")
        pyautogui.moveTo(x, y, duration=MOVE_DURATION)
        pyautogui.click(x, y, button=BUTTON)
        time.sleep(DELAY_BETWEEN_CLICKS)

    print("Done.")

if __name__ == "__main__":
    main()
