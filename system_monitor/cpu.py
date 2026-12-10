import psutil

history = {}

def get_usage(per_core = False) -> float | list[float]:
    """Returns the current CPU usage as a percentage, if per core, returns a list of current usages per core."""
    
    reading_per_core = psutil.cpu_percent(interval=1, percpu=True)

    if not isinstance(reading_per_core, list):
        raise Exception("Readings are not a list.")

    for core in reading_per_core:
        if core < 0.0 or core > 100.0:
            raise ValueError("Reading is out of 0 to 100.")

    for core in history:
        history[core].append(reading_per_core[core])
    
    if per_core:
        return reading_per_core
    else:
        avg = 0
        for x in range(len(reading_per_core)):
            avg += reading_per_core[x]
        return avg / (len(reading_per_core))


def get_cores() -> int:
    """Returns the number of cores."""
    return psutil.cpu_count()


def get_history(length = 60, per_core = False) -> list[float] | list[list[float]]:
    """Returns a history of CPU readings, default is last 60 readings."""
    if not history:
        return []

    if length > len(history[0]):
        length = len(history[0])

    value = []
    if per_core:
        for core in history:
            value.append([])
            i = 0
            value[core] = history[core][-length:]
    else:
        for i in range(length):
            avg = 0
            for core in history:
                avg += history[core][-(length - i)]
            value.append(avg / get_cores())

    return value


def initialise_history():
    for x in range(get_cores()):
        history.update({x: []})


