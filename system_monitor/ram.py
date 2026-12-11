import psutil

history = []

def get_total(format = "b") -> float:
    """Returns the total RAM in the system in B, MB, or GB."""
    value = psutil.virtual_memory()
    match format:
        case "b":
            return value.total
        case "mb":
            return value.total / 1024 / 1024
        case "gb":
            return value.total / 1024 / 1024 /1024


def get_percentage() -> float:
    """Returns the current used RAM percentage."""
    value = psutil.virtual_memory()
    history.append(value.percent)
    return value.percent


def get_available(format = "b") -> float:
    """Returns the current availabel RAM in B, MB, or GB."""
    value = psutil.virtual_memory()
    history
    match format:
        case "b":
            return value.available
        case "mb":
            return value.available / 1024 / 1024
        case "gb":
            return value.available / 1024 / 1024 /1024


def get_history(length=60) -> list[float]:
    """Returns a list of the past length number of readings in B, MB, or GB."""
    if not history:
        return []

    if length > len(history):
        length = len(history)

    return history[-length:]
