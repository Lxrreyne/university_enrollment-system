"""ui/components/watermark.py

Big faded QCU logo that sits behind everything else on a page.

No extra modules needed: the fading is already baked into
ui/assets/qculogo_faded.png (logo at 10% opacity on the #F1F3F5 page colour),
so plain tkinter only has to load it and place it at the back of the page.

If the logo cannot be loaded, the page is still shown normally and the
reason is printed in the terminal.
"""

import tkinter as tk
from pathlib import Path

PAGE_BG = "#F1F3F5"
LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "qculogo_faded.png"


class Watermark(tk.Label):

    def __init__(self, parent, bg=PAGE_BG):
        photo = tk.PhotoImage(master=parent, file=str(LOGO_PATH))

        super().__init__(parent, bg=bg, bd=0, highlightthickness=0, image=photo)
        self._photo = photo  # keep a reference so Tk does not discard the image

        self.place(relx=0.5, rely=0.5, anchor="center")
        self.lower()  # behind every other widget in the page


def add_watermark(page_frame):
    """Add the watermark once per frame. Never raises, so it cannot break a page."""
    for child in page_frame.winfo_children():
        if isinstance(child, Watermark):
            return child

    try:
        return Watermark(page_frame)
    except Exception as error:
        print(f"[watermark] skipped, could not load {LOGO_PATH}: {error}")
        return None