from themes import get_theme 


import time
import sys
import os

import themes

# ANSI color codes
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
RESET = "\033[0m"

spinner_frames = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def progress_bar(progress, total, bar_length=30, theme=None):
    filled = int(bar_length * (progress/total))
    bar = f"{theme['accent']}{'█' * filled}{theme['reset']}{'░' * (bar_length - filled)}"
    return bar 

def countdown(minutes, theme_name="neon"):
    theme = get_theme(theme_name)
    total_seconds = minutes * 60
    clear_console()
    print(f"{theme['primary']}🎯 Focus Timer Started — {minutes} minutes{theme['reset']}\n")


    for remaining in range(total_seconds, -1, -1):
        mins = remaining // 60
        secs = remaining % 60

        # Spinner animation
        spinner = spinner_frames[remaining % len(spinner_frames)]

        # Progress bar
        bar = progress_bar(total_seconds - remaining, total_seconds, theme=theme)

        f"\r{theme['secondary']}{spinner} "
        f"{theme['accent']}{mins:02d}:{secs:02d} "
        f"{theme['reset']} | {bar}"


        sys.stdout.flush()
        time.sleep(0.1)

    clear_console()