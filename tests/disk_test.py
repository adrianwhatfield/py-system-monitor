import pytest
from system_monitor import disk
import psutil

##########################################################################
## get_total()
##########################################################################

def test_get_total_return_correct(monkeypatch):
    """Test to assert that get_total() returns the correct used disk space in bytes."""
    class mock_disk:
        total=21378641920
        used=4809781248
        percent=22.5

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path="/": mock_disk()
    )

    assert disk.DiskStats().get_total() == 21378641920



##########################################################################
## get_usage()
##########################################################################

def test_get_usage_return_correct(monkeypatch):
    """Test to assert that get_usage() returns the correct used disk space in bytes."""
    class mock_disk:
        total=21378641920
        used=4809781248
        percent=22.5

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path="/": mock_disk()
    )

    assert disk.DiskStats().get_usage() == 4809781248



##########################################################################
## get_percentage()
##########################################################################

def test_get_percent(monkeypatch):
    """Test to assert that get_percentage() returns the correct percentage of available disk space."""
    class mock_disk:
        total=21378641920
        used=4809781248
        percent=22.5

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path="/": mock_disk()
    )

    assert disk.DiskStats().get_percentage() == 22.5

