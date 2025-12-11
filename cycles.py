from time_py import countdown
from sounds import beep

def pomodoro(focus_minutes=25, break_minutes=5, cycles=4, theme="neon"):
    for i in range(cycles):
        print(f"\n🔵 Focus Session {i+1}/{cycles}")
        countdown(focus_minutes, theme)
        beep()

        if i < cycles - 1:
            print("\n🟢 Break Time")
            countdown(break_minutes,theme)
            beep()

    print("\n🎉 All cycles complete! Great work.")
