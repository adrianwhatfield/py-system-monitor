import psutil

class DiskStats:
    """Class to get disk statistics."""

    @staticmethod
    def get_usage() -> float:
        """Return the total used disk space.
        Returns:
            float: Usage of disk in bytes.
        """
        usage = psutil.disk_usage("/")
        return usage.used


    @staticmethod
    def get_total() -> float:
        """Return the total disk space.
        Returns:
            float: Total used disk space in bytes.
        """
        usage = psutil.disk_usage("/")
        return usage.total


    @staticmethod
    def get_percentage() -> float:
        """Return the used disk space as a percentage.
        Returns:
            float: Percentage of used disk space.
        """
        usage = psutil.disk_usage("/").percent
        return usage
