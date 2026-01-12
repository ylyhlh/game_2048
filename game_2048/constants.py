"""
This module defines the constants used throughout the 2048 game application.
It includes color palettes, font settings, and grid dimensions to ensure
a consistent look and feel.
"""

class Constants:
    """
    A container for all game-related constants.
    
    Attributes:
        GRID_SIZE (int): The dimension of the square grid (e.g., 4 for a 4x4 grid).
        FONT (str): The primary font family used for the game UI.
        COLORS (dict): A dictionary containing general UI colors such as background and empty cells.
        TILE_COLORS (dict): A mapping of tile values to their respective background and foreground colors.
    """
    
    # Grid configuration
    GRID_SIZE: int = 4
    
    # UI Look and Feel
    FONT: str = "Verdana"
    CELL_WIDTH: int = 100
    CELL_HEIGHT: int = 100
    CELL_PADDING: int = 10
    WINDOW_SIZE: str = "500x500"
    
    # General UI Colors (Hex codes)
    COLORS: dict = {
        "GRID_BG": "#bbada0",          # The main background color of the grid container
        "EMPTY_CELL": "#cdc1b4",       # The color of an empty tile slot
        "WINDOW_BG": "#faf8ef",        # The background color of the main window
        "SCORE_LABEL_BG": "#bbada0",   # Background for the score display
        "TEXT_COLOR": "#776e65",       # Default text color for labels
        "BUTTON_BG": "#8f7a66",        # Background for buttons (e.g., Restart)
        "BUTTON_FG": "#f9f6f2"         # Text color for buttons
    }
    
    # Tile-specific colors (Background and Foreground/Text)
    # Mapping: value -> {"bg": hex_color, "fg": hex_color}
    TILE_COLORS: dict = {
        2: {"bg": "#eee4da", "fg": "#776e65"},
        4: {"bg": "#ede0c8", "fg": "#776e65"},
        8: {"bg": "#f2b179", "fg": "#f9f6f2"},
        16: {"bg": "#f59563", "fg": "#f9f6f2"},
        32: {"bg": "#f67c5f", "fg": "#f9f6f2"},
        64: {"bg": "#f65e3b", "fg": "#f9f6f2"},
        128: {"bg": "#edcf72", "fg": "#f9f6f2"},
        256: {"bg": "#edcc61", "fg": "#f9f6f2"},
        512: {"bg": "#edc850", "fg": "#f9f6f2"},
        1024: {"bg": "#edc53f", "fg": "#f9f6f2"},
        2048: {"bg": "#edc22e", "fg": "#f9f6f2"},
        # Fallback for values higher than 2048
        "beyond": {"bg": "#3c3a32", "fg": "#f9f6f2"}
    }

    # Key bindings mapping for convenience
    KEY_MAPPINGS: dict = {
        "Up": "up",
        "Down": "down",
        "Left": "left",
        "Right": "right",
        "w": "up",
        "s": "down",
        "a": "left",
        "d": "right",
        "W": "up",
        "S": "down",
        "A": "left",
        "D": "right"
    }

    # Persistence settings
    SCORE_FILE: str = "best_score.json"
