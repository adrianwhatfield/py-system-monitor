import psutil

class RamStats:
    """Class to get and store RAM statistics.
    Attributes:
        history (list[float]): List of usage percentages."""


    def __init__(self):
        self.history: list[float] = []


    @staticmethod
    def get_total() -> float:
        """Returns the total RAM in the system."""
        value = psutil.virtual_memory()
        return value.total


    def get_percentage(self) -> float:
        """Returns the current used RAM percentage."""
        value = psutil.virtual_memory()
        self.history.append(value.percent)
        return value.percent


    @staticmethod
    def get_available() -> float:
        """Returns the current available RAM."""
        value = psutil.virtual_memory()
        return value.available


    def get_history(self, length=60) -> list[float]:
        """Returns a list of the past length number of readings as a percentage."""
        if not self.history:
            return []

        if length > len(self.history):
            length = len(self.history)

        return self.history[-length:]
