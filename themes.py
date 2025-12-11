# Color themes using ANSI escape codes

THEMES = {
    "neon": {
        "primary": "\033[95m",   # hot pink
        "secondary": "\033[96m", # neon cyan
        "accent": "\033[92m",    # bright green
        "reset": "\033[0m"
    },
    "cyberpunk": {
        "primary": "\033[95m",   # purple
        "secondary": "\033[93m", # yellow
        "accent": "\033[91m",    # red
        "reset": "\033[0m"
    },
    "pastel": {
        "primary": "\033[94m",   # soft blue
        "secondary": "\033[95m", # soft purple
        "accent": "\033[97m",    # white
        "reset": "\033[0m"
    },
    "hacker": {
        "primary": "\033[92m",   # green
        "secondary": "\033[32m", # darker green
        "accent": "\033[90m",    # grey
        "reset": "\033[0m"
    }
}

def get_theme(name):
    return THEMES.get(name, THEMES["neon"])
