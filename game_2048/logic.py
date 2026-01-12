"""
This module contains the GameLogic class which handles the core mechanics of the 2048 game,
including tile movement, merging, score calculation, and win/loss detection.
"""

import random
from typing import List, Tuple
from constants import Constants

class GameLogic:
    """
    Handles the 4x4 matrix operations for the 2048 game.
    
    Attributes:
        matrix (List[List[int]]): The 4x4 grid representing the game board.
        score (int): The current session score.
        history_score (int): A tracker for score history (as per design).
        game_over (bool): Flag indicating if the game has ended in a loss.
        won (bool): Flag indicating if the player has reached the 2048 tile.
    """

    def __init__(self):
        """Initializes the game state."""
        self.matrix: List[List[int]] = []
        self.score: int = 0
        self.history_score: int = 0
        self.game_over: bool = False
        self.won: bool = False
        self.start_game()

    def start_game(self) -> None:
        """Resets the game board and state to start a new game."""
        self.matrix = [[0] * Constants.GRID_SIZE for _ in range(Constants.GRID_SIZE)]
        self.score = 0
        self.history_score = 0
        self.game_over = False
        self.won = False
        # Add two initial tiles
        self.add_new_tile()
        self.add_new_tile()

    def add_new_tile(self) -> None:
        """Adds a new tile (2 or 4) to a random empty cell in the matrix."""
        empty_cells = [
            (r, c) for r in range(Constants.GRID_SIZE)
            for c in range(Constants.GRID_SIZE) if self.matrix[r][c] == 0
        ]
        if empty_cells:
            r, c = random.choice(empty_cells)
            # 90% chance for 2, 10% chance for 4
            self.matrix[r][c] = 2 if random.random() < 0.9 else 4

    def move(self, direction: str) -> bool:
        """
        Moves the tiles in the specified direction and merges them.
        
        Args:
            direction (str): One of 'up', 'down', 'left', 'right'.
            
        Returns:
            bool: True if the matrix changed as a result of the move, False otherwise.
        """
        if self.game_over:
            return False

        # Store original state to check for changes
        original_matrix = [row[:] for row in self.matrix]
        
        # Transform the matrix so that we always perform a "move left"
        if direction == "left":
            pass
        elif direction == "right":
            self.matrix = self._reverse(self.matrix)
        elif direction == "up":
            # Rotate 3 times clockwise = 1 time counter-clockwise
            self.matrix = self._rotate_clockwise(self.matrix)
            self.matrix = self._rotate_clockwise(self.matrix)
            self.matrix = self._rotate_clockwise(self.matrix)
        elif direction == "down":
            self.matrix = self._rotate_clockwise(self.matrix)

        # Core logic: Compress -> Merge -> Compress
        self.matrix, changed_c1 = self._compress(self.matrix)
        self.matrix, changed_m, score_inc = self._merge(self.matrix)
        self.matrix, changed_c2 = self._compress(self.matrix)
        
        self.score += score_inc
        self.history_score = self.score # Keep history updated

        # Transform the matrix back to original orientation
        if direction == "left":
            pass
        elif direction == "right":
            self.matrix = self._reverse(self.matrix)
        elif direction == "up":
            self.matrix = self._rotate_clockwise(self.matrix)
        elif direction == "down":
            self.matrix = self._rotate_clockwise(self.matrix)
            self.matrix = self._rotate_clockwise(self.matrix)
            self.matrix = self._rotate_clockwise(self.matrix)

        # Check if any tile reached 2048
        for row in self.matrix:
            if 2048 in row:
                self.won = True

        # Check if the matrix actually changed
        moved = self.matrix != original_matrix
        
        # If no moves are possible anywhere, it's game over
        if not self.can_move():
            self.game_over = True
            
        return moved

    def can_move(self) -> bool:
        """
        Checks if any moves are possible on the current board.
        
        Returns:
            bool: True if a move is possible, False otherwise.
        """
        # Check for empty cells
        for r in range(Constants.GRID_SIZE):
            for c in range(Constants.GRID_SIZE):
                if self.matrix[r][c] == 0:
                    return True
        
        # Check for adjacent identical tiles (horizontal and vertical)
        for r in range(Constants.GRID_SIZE):
            for c in range(Constants.GRID_SIZE):
                # Check right neighbor
                if c < Constants.GRID_SIZE - 1:
                    if self.matrix[r][c] == self.matrix[r][c + 1]:
                        return True
                # Check bottom neighbor
                if r < Constants.GRID_SIZE - 1:
                    if self.matrix[r][c] == self.matrix[r + 1][c]:
                        return True
        
        return False

    def _compress(self, grid: List[List[int]]) -> Tuple[List[List[int]], bool]:
        """
        Shifts all non-zero tiles to the left, filling gaps.
        
        Returns:
            Tuple[List[List[int]], bool]: The new grid and whether any tile shifted.
        """
        new_grid = [[0] * Constants.GRID_SIZE for _ in range(Constants.GRID_SIZE)]
        changed = False
        for r in range(Constants.GRID_SIZE):
            fill_pos = 0
            for c in range(Constants.GRID_SIZE):
                if grid[r][c] != 0:
                    new_grid[r][fill_pos] = grid[r][c]
                    if fill_pos != c:
                        changed = True
                    fill_pos += 1
        return new_grid, changed

    def _merge(self, grid: List[List[int]]) -> Tuple[List[List[int]], bool, int]:
        """
        Merges adjacent identical tiles to the left.
        
        Returns:
            Tuple[List[List[int]], bool, int]: The new grid, whether any merge happened, and score gained.
        """
        changed = False
        score_increment = 0
        for r in range(Constants.GRID_SIZE):
            for c in range(Constants.GRID_SIZE - 1):
                if grid[r][c] != 0 and grid[r][c] == grid[r][c + 1]:
                    grid[r][c] *= 2
                    score_increment += grid[r][c]
                    grid[r][c + 1] = 0
                    changed = True
        return grid, changed, score_increment

    def _rotate_clockwise(self, grid: List[List[int]]) -> List[List[int]]:
        """
        Rotates the grid 90 degrees clockwise.
        
        Returns:
            List[List[int]]: The rotated grid.
        """
        # Zip with reversed rows effectively rotates clockwise
        return [list(row) for row in zip(*grid[::-1])]

    def _reverse(self, grid: List[List[int]]) -> List[List[int]]:
        """
        Reverses the order of elements in each row.
        
        Returns:
            List[List[int]]: The grid with reversed rows.
        """
        return [row[::-1] for row in grid]
