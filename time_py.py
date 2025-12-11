import time
import sys
import os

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

def progress_bar(progress, total, bar_length=30):
    filled = int(bar_length * (progress/total))

    bar = f"{GREEN}{'█' * filled}{RESET}{'░' * (bar_length - filled)}"
    return bar 

def countdown_timer(minutes):
    total_seconds = minutes * 60
    clear_console()
    print(f"{MAGENTA}🎯 Focus Timer Started — {minutes} minutes{RESET}\n")

    for remaining in range(total_seconds, -1, -1):
        mins = remaining // 60
        secs = remaining % 60

        # Spinner animation
        spinner = spinner_frames[remaining % len(spinner_frames)]

        # Progress bar
        bar = progress_bar(total_seconds - remaining, total_seconds)

        # Display
        sys.stdout.write(
            f"\r{CYAN}{spinner} "
            f"{YELLOW}{mins:02d}:{secs:02d} "
            f"{RESET} | {bar}"
        )
        sys.stdout.flush()
        time.sleep(0.1)

    clear_console()
    print(f"{GREEN}✅ Time's up! Great work.{RESET}")
    print(f"{MAGENTA}✨ Take a break, you earned it.{RESET}")

#Running timer
countdown_timer(25)