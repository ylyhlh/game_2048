"""
2048 Game - Main Entry Point

This module serves as the entry point for the 2048 game application. It coordinates
the initialization of the game logic, the persistence layer for high scores, 
and the graphical user interface.
"""

from logic import GameLogic
from ui import GameUI, ScoreManager
from constants import Constants


def main() -> None:
    """
    Initializes and starts the 2048 game application.
    
    This function follows the Model-View-Controller (MVC) inspired architecture:
    1. Model: GameLogic handles the grid, tile merging, and game state.
    2. Persistence: ScoreManager handles saving and loading the high score.
    3. View/Controller: GameUI manages the tkinter window and user input.
    """
    # Initialize the core game logic (Model)
    # The GameLogic constructor automatically calls start_game() to set up the initial 4x4 grid.
    logic: GameLogic = GameLogic()

    # Initialize the score manager (Persistence)
    # It uses the default filename specified in the Constants class.
    score_manager: ScoreManager = ScoreManager(filename=Constants.SCORE_FILE)

    # Initialize the graphical user interface (View & Controller)
    # The GameUI class takes the logic and score_manager instances to bridge the 
    # game mechanics with the visual representation and event handling.
    # Note: Although the sequence diagram suggests passing 'best_score', the 
    # provided GameUI implementation requires the 'score_manager' object.
    app: GameUI = GameUI(logic=logic, score_manager=score_manager)

    # Start the main event loop
    # This call is blocking and will keep the application running until the window is closed.
    app.start()


if __name__ == "__main__":
    # Execute the main function
    main()
