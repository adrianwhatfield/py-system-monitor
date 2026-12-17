import pytest
from system_monitor import ram
import psutil

##########################################################################
## get_total()
##########################################################################

def test_get_total_return_correct(monkeypatch):
    """Test to assert that get_total() returns the correct amount of ram in bytes."""
    class mock_mem:
        total=10367352832
        available=6472179712
        percent=37.6
        used=8186245120

    monkeypatch.setattr(
        "psutil.virtual_memory",
        lambda: mock_mem()
    )

    assert ram.RamStats().get_total() == 10367352832



##########################################################################
## get_available()
##########################################################################

def test_get_available_return_correct(monkeypatch):
    """Test to assert that get_available() returns the correct amount of ram in bytes."""
    class mock_mem:
        total=10367352832
        available=6472179712
        percent=37.6
        used=8186245120

    monkeypatch.setattr(
        "psutil.virtual_memory", 
        lambda: mock_mem()
    )

    assert ram.RamStats().get_available() == 6472179712


##########################################################################
## get_percentage()
##########################################################################

def test_get_percent(monkeypatch):
    """Test to assert that get_percentage() returns the correct percentage of available ram."""
    class mock_mem:
        total=10367352832
        available=6472179712
        percent=37.6
        used=8186245120

    monkeypatch.setattr(
        "psutil.virtual_memory", 
        lambda: mock_mem()
    )

    assert ram.RamStats().get_percentage() == 37.6

    ##########################################################################
## get_history()
##########################################################################

def test_get_history_correct(monkeypatch):
    """Test to assert that get_history() returns the correct history of ram."""
    test_history = [10.0, 20.0, 30.0, 25.0, 20.0]
    r = ram.RamStats()

    monkeypatch.setattr(
        r,
        "history",
        test_history
    )

    assert r.get_history(length=3) == [30.0, 25.0, 20.0]

def test_get_history_length_longer_than_history(monkeypatch):
    """Test to assert that get_history() returns entire history when the length is longer than the recorded history."""
    test_history = [10.0, 20.0, 30.0, 25.0, 20.0]
    r = ram.RamStats()

    monkeypatch.setattr(
        r,
        "history",
        test_history
    )
    
    assert r.get_history(length=10) == [10.0, 20.0, 30.0, 25.0, 20.0]
