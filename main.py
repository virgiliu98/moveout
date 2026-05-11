import time
import pyautogui

INTERVAL_SECONDS = 20

print("Attivo. CTRL+C per uscire.")

try:
    while True:
        pyautogui.moveRel(1, 0, duration=0.1)
        pyautogui.moveRel(-1, 0, duration=0.1)
        time.sleep(INTERVAL_SECONDS)

except KeyboardInterrupt:
    print("\nFermato.")