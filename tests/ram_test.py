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

    assert ram.get_total() == 10367352832

def test_get_total_return_MB(monkeypatch):
    """Test to assert that get_total() returns the correct amount of ram in MB."""
    class mock_mem:
        total=10367352832
        available=6472179712
        percent=37.6
        used=8186245120

    monkeypatch.setattr(
        "psutil.virtual_memory", 
        lambda: mock_mem()
    )

    assert ram.get_total(format="mb") == 9887.078125

def test_get_total_return_GB(monkeypatch):
    """Test to assert that get_total() returns the correct amount of ram in GB."""
    class mock_mem:
        total=10367352832
        available=6472179712
        percent=37.6
        used=8186245120

    monkeypatch.setattr(
        "psutil.virtual_memory", 
        lambda: mock_mem()
    )

    assert ram.get_total(format="gb") == 9.655349731445312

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

    assert ram.get_available() == 6472179712

def test_get_available_return_MB(monkeypatch):
    """Test to assert that get_available() returns the correct amount of ram in MB."""
    class mock_mem:
        total=10367352832
        available=6472179712
        percent=37.6
        used=8186245120

    monkeypatch.setattr(
        "psutil.virtual_memory", 
        lambda: mock_mem()
    )

    assert ram.get_available(format="mb") == 6172.3515625

def test_get_available_return_GB(monkeypatch):
    """Test to assert that get_available() returns the correct amount of ram in GB."""
    class mock_mem:
        total=10367352832
        available=6472179712
        percent=37.6
        used=8186245120

    monkeypatch.setattr(
        "psutil.virtual_memory", 
        lambda: mock_mem()
    )

    assert ram.get_available(format="gb") == 6.027687072753906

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

    assert ram.get_percentage() == 37.6

    ##########################################################################
## get_history()
##########################################################################

def test_get_history_correct(monkeypatch):
    """Test to assert that get_history() returns the correct history of ram."""
    test_history = [10.0, 20.0, 30.0, 25.0, 20.0]

    monkeypatch.setattr(
        ram,
        "history",
        test_history
    )

    assert ram.get_history(length=3) == [30.0, 25.0, 20.0]

def test_get_history_length_longer_than_history(monkeypatch):
    """Test to assert that get_history() returns entire history when the length is longer than the recorded history."""
    test_history = [10.0, 20.0, 30.0, 25.0, 20.0]

    monkeypatch.setattr(
        ram,
        "history",
        test_history
    )
    
    assert ram.get_history(length=10) == [10.0, 20.0, 30.0, 25.0, 20.0]
