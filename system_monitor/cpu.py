import psutil

history = {}

class CpuStats:
    """Class that holds the CPU stat history and methods to get stats.

    Attributes:
        history (dict{int: float}): The history of the the CPU percentages from core 0 to n."""

    def __init__(self):
        self.history: dict[int: float] = {}
        self.initialise_history()

    def get_usage(self, per_core = False) -> float | list[float]:
        """Returns the current CPU usage as a percentage, if per core, returns a list of current usages per core."""

        reading_per_core = psutil.cpu_percent(interval=1, percpu=True)

        if not isinstance(reading_per_core, list):
            raise Exception("Readings are not a list.")

        for core in reading_per_core:
            if core < 0.0 or core > 100.0:
                raise ValueError("Reading is out of 0 to 100.")

        for core in history:
            self.history[core].append(reading_per_core[core])

        if per_core:
            return reading_per_core
        else:
            avg = 0
            for x in range(len(reading_per_core)):
                avg += reading_per_core[x]
            return avg / (len(reading_per_core))


    @staticmethod
    def get_cores() -> int:
        """Returns the number of cores."""
        return psutil.cpu_count()


    def get_history(self, length = 60, per_core = False) -> list[float] | list[list[float]]:
        """Returns a history of CPU readings, default is last 60 readings."""
        if not self.history:
            return []

        if length > len(self.history[0]):
            length = len(self.history[0])

        value = []
        if per_core:
            for core in self.history:
                value.append([])
                i = 0
                value[core] = self.history[core][-length:]
        else:
            for i in range(length):
                avg = 0
                for core in self.history:
                    avg += self.history[core][-(length - i)]
                value.append(avg / self.get_cores())

        return value


    def initialise_history(self):
        for x in range(self.get_cores()):
            self.history.update({x: []})


