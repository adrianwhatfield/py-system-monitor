import pytest
from system_monitor import cpu
import psutil

##########################################################################
## get_usage()
##########################################################################

def test_get_usage_correct_percentage_per_core(monkeypatch):
    """Test to assert that get_usage(per_core=True) returns a list of correct floats."""
    monkeypatch.setattr(
        "psutil.cpu_percent", 
        lambda interval=1, percpu=True:
            [80.0, 75.0, 85.0, 60.0]
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 4
    )
    assert cpu.CpuStats().get_usage(per_core=True) == [80.0, 75.0, 85.0, 60.0]

def test_get_usage_correct_percentage_average(monkeypatch):
    """Test to assert that get_usage(per_core=False) returns a float which is the average of all of the cores."""
    monkeypatch.setattr(
        "psutil.cpu_percent", 
        lambda interval=1, percpu=True:
            [80.0, 75.0, 85.0, 60.0]
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 4
    )
    assert cpu.CpuStats().get_usage(per_core=False) == 75.0

def test_get_usage_single_core_per_core(monkeypatch):
    """Test to assert that get_usage(per_core=False) returns a float which is the average of all of the cores."""
    monkeypatch.setattr(
        "psutil.cpu_percent", 
        lambda interval=1, percpu=True:
            [80.0]
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 1
    )
    assert cpu.CpuStats().get_usage(per_core=True) == [80.0]

def test_get_usage_single_core_average(monkeypatch):
    """Test to assert that get_usage(per_core=False) returns a float which is the average of all of the cores."""
    monkeypatch.setattr(
        "psutil.cpu_percent", 
        lambda interval=1, percpu=True:
            [80.0]
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 1
    )
    assert cpu.CpuStats().get_usage(per_core=False) == 80.0

def test_get_usage_returns_error_not_list(monkeypatch):
    """Test to assert that get_usage(per_core=False) returns a float which is the average of all of the cores."""
    monkeypatch.setattr(
        "psutil.cpu_percent", 
        lambda interval=1, percpu=True:
            50.0
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 4
    )
    with pytest.raises(Exception, match="Readings are not a list."):
        cpu.CpuStats().get_usage()

def test_get_usage_returns_value_error(monkeypatch):
    """Test to assert that get_usage(per_core=False) returns a float which is the average of all of the cores."""
    monkeypatch.setattr(
        "psutil.cpu_percent", 
        lambda interval=1, percpu=True:
            [-50.0, 110.0]
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 2
    )
    with pytest.raises(ValueError, match="Reading is out of 0 to 100."):
        cpu.CpuStats().get_usage()


##########################################################################
## get_cores()
##########################################################################

def test_get_cores_return_correct(monkeypatch):
    """Test to assert that get_cores(per_core=True) returns the correct int of core number."""
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 4
    )
    assert cpu.CpuStats().get_cores() == 4


##########################################################################
## get_history()
##########################################################################

def test_get_history_per_core(monkeypatch):
    """Test to assert that get_history(per_core=True) returns correct values."""
    c = cpu.CpuStats()

    test_history = {
        0: [10.0, 20.0, 30.0],
        1: [30.0, 40.0, 50.0]
    }

    monkeypatch.setattr(
        c,
        "history",
        test_history
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 2
    )
    assert c.get_history(length=2, per_core=True) == [
        [20.0, 30.0],
        [40.0, 50.0]
    ]

def test_get_history_average(monkeypatch):
    """Test to assert that get_history(per_core=False) returns correct values."""
    c = cpu.CpuStats()

    test_history = {
        0: [10.0, 20.0, 30.0],
        1: [30.0, 40.0, 50.0]
    }

    monkeypatch.setattr(
        c,
        "history",
        test_history
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 2
    )

    assert c.get_history(length=2, per_core=False) == [30.0, 40.0]

def test_get_history_no_history(monkeypatch):
    """Test to assert that get_history() when no history has been recorded returns an empty list."""
    c = cpu.CpuStats()
    test_history = {}

    monkeypatch.setattr(
        c,
        "history",
        test_history
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 2
    )
    assert c.get_history(length=2, per_core=False) == []

def test_get_history_length_longer_than_history(monkeypatch):
    """Test to assert that get_history(per_core=False) returns correct values."""
    c = cpu.CpuStats()
    test_history = {
        0: [10.0, 20.0, 30.0],
        1: [30.0, 40.0, 50.0]
    }

    monkeypatch.setattr(
        c,
        "history",
        test_history
    )
    monkeypatch.setattr(
        "psutil.cpu_count",
        lambda: 2
    )
    assert c.get_history(length=5, per_core=False) == [20.0, 30.0, 40.0]
