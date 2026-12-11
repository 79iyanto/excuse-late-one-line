import os
ENTRY_TEXT = "Sorry I am late — my alarm, my Wi-Fi, and my motivation all decided to update at the same time."
if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
