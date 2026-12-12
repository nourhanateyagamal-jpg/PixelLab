"""
main.py - the entry point of PixelLab.

Run this file to start the application.
"""

from app import PixelLabApp

if __name__ == "__main__":
    app = PixelLabApp()   # create the main window
    app.mainloop()        # keep the window open and listen for clicks
