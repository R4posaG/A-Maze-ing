class AmazingError(Exception):
    """Exception raised for all maze related errors."""

    def __init__(self, message: str) -> None:
        """Initializes AmazingError with a custom error message.

        Args:
            message: The error description to display.
        """
        self.message = "\n=== A-Maze-ing ===\n\nCaught A-Maze-ing error: "
        super().__init__(self.message + message)
