"""
This module handles the graphical user interface for the 2048 game using tkinter.
It includes the GameUI class for rendering the game board and the ScoreManager
class for persisting the high score.
"""

import json
import os
import tkinter as tk
from tkinter import messagebox
from typing import List, Optional

from constants import Constants
from logic import GameLogic


class ScoreManager:
    """Handles the persistence of the best score using a local JSON file."""

    def __init__(self, filename: str = Constants.SCORE_FILE):
        """Initializes the ScoreManager with a filename.

        Args:
            filename: The path to the file where the best score is stored.
        """
        self.filename: str = filename

    def get_best_score(self) -> int:
        """Reads the best score from the local file.

        Returns:
            The best score, or 0 if the file does not exist or is invalid.
        """
        if not os.path.exists(self.filename):
            return 0
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data.get("best_score", 0)
        except (json.JSONDecodeError, IOError, AttributeError):
            return 0

    def save_best_score(self, score: int) -> None:
        """Saves the best score to the local file if it's a new record.

        Args:
            score: The score to evaluate for saving.
        """
        try:
            current_best = self.get_best_score()
            if score > current_best:
                with open(self.filename, "w", encoding="utf-8") as f:
                    json.dump({"best_score": score}, f)
        except IOError as e:
            print(f"Error saving best score: {e}")


class GameUI:
    """The main UI class for the 2048 game, managing the tkinter window and events."""

    def __init__(self, logic: GameLogic, score_manager: ScoreManager):
        """Initializes the GameUI with logic and persistence components.

        Args:
            logic: An instance of the GameLogic class.
            score_manager: An instance of the ScoreManager class.
        """
        self.logic: GameLogic = logic
        self.score_manager: ScoreManager = score_manager
        self.best_score: int = self.score_manager.get_best_score()
        self._won_notified: bool = False

        # Root window setup
        self.root: tk.Tk = tk.Tk()
        self.root.title("2048 - Python Edition")
        self.root.geometry(Constants.WINDOW_SIZE)
        self.root.configure(bg=Constants.COLORS["WINDOW_BG"])
        self.root.resizable(False, False)

        # UI Components
        self.main_grid: Optional[tk.Frame] = None
        self.cells: List[List[tk.Label]] = []
        self.score_label: Optional[tk.Label] = None
        self.best_score_label: Optional[tk.Label] = None

        self.init_gui()
        self.update_grid()

        # Bind keyboard events
        self.root.bind("<Key>", self.handle_keypress)

    def init_gui(self) -> None:
        """Initializes the graphical components of the game."""
        # Header Frame for Title and Scores
        header_frame = tk.Frame(self.root, bg=Constants.COLORS["WINDOW_BG"])
        header_frame.pack(pady=20, padx=20, fill="x")

        # Title
        title_label = tk.Label(
            header_frame,
            text="2048",
            font=(Constants.FONT, 36, "bold"),
            bg=Constants.COLORS["WINDOW_BG"],
            fg=Constants.COLORS["TEXT_COLOR"]
        )
        title_label.pack(side="left")

        # Score Container
        score_container = tk.Frame(header_frame, bg=Constants.COLORS["WINDOW_BG"])
        score_container.pack(side="right")

        self.score_label = self._create_score_box(score_container, "SCORE", self.logic.score)
        self.score_label.pack(side="left", padx=5)

        self.best_score_label = self._create_score_box(score_container, "BEST", self.best_score)
        self.best_score_label.pack(side="left", padx=5)

        # Main Grid Frame
        self.main_grid = tk.Frame(
            self.root,
            bg=Constants.COLORS["GRID_BG"],
            bd=5,
            relief="flat"
        )
        self.main_grid.pack(pady=10, padx=20)

        # Initialize the 4x4 grid of labels
        for r in range(Constants.GRID_SIZE):
            row_cells = []
            for c in range(Constants.GRID_SIZE):
                cell = tk.Label(
                    self.main_grid,
                    text="",
                    bg=Constants.COLORS["EMPTY_CELL"],
                    font=(Constants.FONT, 22, "bold"),
                    width=4,
                    height=2
                )
                cell.grid(row=r, column=c, padx=5, pady=5)
                row_cells.append(cell)
            self.cells.append(row_cells)

        # Restart Button
        restart_btn = tk.Button(
            self.root,
            text="New Game",
            font=(Constants.FONT, 12, "bold"),
            bg=Constants.COLORS["BUTTON_BG"],
            fg=Constants.COLORS["BUTTON_FG"],
            command=self.restart_game,
            relief="flat",
            padx=20,
            pady=10,
            cursor="hand2"
        )
        restart_btn.pack(pady=10)

    def _create_score_box(self, parent: tk.Frame, label_text: str, value: int) -> tk.Label:
        """Helper to create a styled score label box.

        Args:
            parent: The parent tkinter widget.
            label_text: The text for the label (e.g., "SCORE").
            value: The initial score value.

        Returns:
            A configured tk.Label object.
        """
        return tk.Label(
            parent,
            text=f"{label_text}\n{value}",
            font=(Constants.FONT, 10, "bold"),
            bg=Constants.COLORS["SCORE_LABEL_BG"],
            fg="white",
            width=8,
            height=2
        )

    def update_grid(self) -> None:
        """Updates the UI grid and scores based on the current logic state."""
        for r in range(Constants.GRID_SIZE):
            for c in range(Constants.GRID_SIZE):
                value = self.logic.matrix[r][c]
                if value == 0:
                    self.cells[r][c].configure(
                        text="",
                        bg=Constants.COLORS["EMPTY_CELL"]
                    )
                else:
                    colors = Constants.TILE_COLORS.get(value, Constants.TILE_COLORS["beyond"])
                    self.cells[r][c].configure(
                        text=str(value),
                        bg=colors["bg"],
                        fg=colors["fg"]
                    )

        # Update current score display
        if self.score_label:
            self.score_label.configure(text=f"SCORE\n{self.logic.score}")
        
        # Update best score logic (Saving is handled in handle_keypress)
        if self.logic.score > self.best_score:
            self.best_score = self.logic.score
            
        if self.best_score_label:
            self.best_score_label.configure(text=f"BEST\n{self.best_score}")

        self.root.update_idletasks()

    def _animate_pop(self, label: tk.Label) -> None:
        """Simulates a 'pop' effect by briefly changing the font size.

        Args:
            label: The tkinter Label widget to animate.
        """
        original_font = (Constants.FONT, 22, "bold")
        large_font = (Constants.FONT, 24, "bold")
        
        label.configure(font=large_font)
        self.root.after(100, lambda: label.configure(font=original_font))

    def handle_keypress(self, event: tk.Event) -> None:
        """Handles keyboard input and triggers game logic updates.

        Args:
            event: The keyboard event containing the key symbol.
        """
        key = event.keysym
        if key not in Constants.KEY_MAPPINGS:
            return

        direction = Constants.KEY_MAPPINGS[key]
        old_score = self.logic.score
        moved = self.logic.move(direction)

        if moved:
            self.logic.add_new_tile()
            self.update_grid()

            # Visual feedback if score increased
            if self.logic.score > old_score and self.score_label:
                self._animate_pop(self.score_label)

            # Save best score if updated
            if self.logic.score >= self.best_score:
                self.score_manager.save_best_score(self.best_score)

            # Check for win condition
            if self.logic.won and not self._won_notified:
                messagebox.showinfo("2048", "Congratulations! You reached 2048!")
                self._won_notified = True

            # Check for game over
            if not self.logic.can_move():
                self.show_game_over()

    def show_game_over(self) -> None:
        """Displays the game over message and handles the restart prompt."""
        # Final save of the best score
        self.score_manager.save_best_score(self.best_score)
        
        msg = f"Game Over! Your score: {self.logic.score}\nTry again?"
        if messagebox.askyesno("Game Over", msg):
            self.restart_game()
        else:
            self.root.destroy()

    def restart_game(self) -> None:
        """Resets the game logic state and refreshes the UI."""
        self.logic.start_game()
        self._won_notified = False
        self.update_grid()

    def start(self) -> None:
        """Starts the tkinter main event loop."""
        self.root.mainloop()
