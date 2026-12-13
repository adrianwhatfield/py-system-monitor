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

    assert disk.get_total() == 21378641920

def test_get_total_return_MB(monkeypatch):
    """Test to assert that get_total() returns the correct used disk space in MB."""
    class mock_disk:
        total=21378641920
        used=4809781248
        percent=22.5

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path="/": mock_disk()
    )

    assert disk.get_total(format="mb") == 20388.26171875

def test_get_total_return_GB(monkeypatch):
    """Test to assert that get_total() returns the correct used disk space in GB."""
    class mock_disk:
        total=21378641920
        used=4809781248
        percent=22.5

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path="/": mock_disk()
    )

    assert disk.get_total(format="gb") == 19.910411834716797

def test_get_total_return_TB(monkeypatch):
    """Test to assert that get_total() returns the correct used disk space in TB."""
    class mock_disk:
        total=21378641920
        used=4809781248
        percent=22.5

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path="/": mock_disk()
    )

    assert disk.get_total(format="tb") == 0.019443761557340622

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

    assert disk.get_usage() == 4809781248

def test_get_usage_return_MB(monkeypatch):
    """Test to assert that get_usage() returns the correct used disk space in MB."""
    class mock_disk:
        total=21378641920
        used=4809781248
        percent=22.5

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path="/": mock_disk()
    )

    assert disk.get_usage(format="mb") == 4586.96484375

def test_get_usage_return_GB(monkeypatch):
    """Test to assert that get_usage() returns the correct used disk space in GB."""
    class mock_disk:
        total=21378641920
        used=4809781248
        percent=22.5

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path="/": mock_disk()
    )

    assert disk.get_usage(format="gb") == 4.479457855224609

def test_get_total_return_TB(monkeypatch):
    """Test to assert that get_total() returns the correct used disk space in TB."""
    class mock_disk:
        total=21378641920
        used=4809781248
        percent=22.5

    monkeypatch.setattr(
        "psutil.disk_usage",
        lambda path="/": mock_disk()
    )

    assert disk.get_usage(format="tb") == 0.004374470561742783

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

    assert disk.get_percentage() == 22.5

