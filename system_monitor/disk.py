import psutil

def get_usage(format = "b") -> float:
    """Return the total used disk space in B, MB, GB, or TB."""
    usage = psutil.disk_usage("/")

    match format:
        case "b":
            return usage.used
        case "mb":
            return usage.used / 1024 / 1024
        case "gb":
            return usage.used / 1024 / 1024 / 1024
        case "tb":
            return usage.used / 1024 / 1024 / 1024 / 1024

def get_total(format = "b") -> float:
    """Return the total disk space in B, MB, GB, or TB."""
    usage = psutil.disk_usage("/")

    match format:
        case "b":
            return usage.total
        case "mb":
            return usage.total / 1024 / 1024
        case "gb":
            return usage.total / 1024 / 1024 / 1024
        case "tb":
            return usage.total / 1024 / 1024 / 1024 / 1024

def get_percentage() -> float:
    """Return the used disk space as a percentage."""
    usage = psutil.disk_usage("/").percent
    return usage
