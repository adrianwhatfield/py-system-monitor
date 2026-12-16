import pytest
import time
import psutil
from system_monitor import network
from collections import OrderedDict

class MockNetwork:
  bytes_sent:  int
  bytes_recv:  int
  time:       int

  def __init__(self, bytes_sent, bytes_recv, time):
    self.bytes_sent = bytes_sent
    self.bytes_recv = bytes_recv
    self.time = time

  @staticmethod
  def array_of_MockNetwork_to_OrderedDicts(
    array: list[MockNetwork]
  ) -> tuple[OrderedDict[int,int], OrderedDict[int,int]]:
    """Convert mock network array to separate send an recv OrderedDicts
    
    Returns:
    tuple[sent(OrderedDict[int,int]), recv(OrderedDict[int,int])]
    """
    output_recv: OrderedDict[int,int] = OrderedDict()
    output_sent: OrderedDict[int,int] = OrderedDict()
    for item in array:
      output_recv[item.time] = item.bytes_recv
      output_sent[item.time] = item.bytes_sent

    return output_sent, output_recv
  

def test_init_NetworkStats(monkeypatch: pytest.MonkeyPatch):
  """Test NetworkStats correctly initializes and performs successful first measure"""
  values: list[MockNetwork] = [
    MockNetwork(100, 200, 1_000_000)
  ]

  monkeypatch.setattr(
    "psutil.net_io_counters",
    lambda: values[0]
  )

  monkeypatch.setattr(time, "monotonic_ns", lambda: values[0].time)

  ns = network.NetworkStats()
  actual_sent, actual_recv = ns._history_sent, ns._history_recv
  
  expect_sent,expect_recv = MockNetwork.array_of_MockNetwork_to_OrderedDicts(values)
  
  assert actual_sent == expect_sent
  assert actual_recv == expect_recv


def test_poll_NetworkStats(monkeypatch: pytest.MonkeyPatch):
  """Test NetworkStats correctly initializes and performs successful first measure"""
  values: list[MockNetwork] = [
    MockNetwork(100, 200, 1_000_000),
    MockNetwork(200, 300, 2_000_000),
    MockNetwork(300, 400, 3_000_000)
  ]

  monkeypatch.setattr(
    "psutil.net_io_counters",
    lambda: values[0]
  )

  monkeypatch.setattr(time, "monotonic_ns", lambda: values[0].time)

  ns = network.NetworkStats()

  for i in range(1,3):
    monkeypatch.setattr(
      "psutil.net_io_counters",
      lambda: values[i]
    )
    monkeypatch.setattr(time, "monotonic_ns", lambda: values[i].time)

    ns.poll()

  actual_sent, actual_recv = ns._history_sent, ns._history_recv
  
  expect_sent,expect_recv = \
    MockNetwork.array_of_MockNetwork_to_OrderedDicts(values)
  
  assert actual_sent == expect_sent
  assert actual_recv == expect_recv


def test_get_current_speed_NetworkStats(monkeypatch: pytest.MonkeyPatch):
  values: list[MockNetwork] = [
    MockNetwork(100, 200, 0),
    MockNetwork(200, 300, 1_000_000_000),
    MockNetwork(300, 300, 3_000_000_000)
  ]

  # initialize ns
  monkeypatch.setattr(
    "psutil.net_io_counters",
    lambda: values[0]
  )
  monkeypatch.setattr(time, "monotonic_ns", lambda: values[0].time)

  ns = network.NetworkStats()

  # first poll, sent 100 B/s, recv 100 B/s
  monkeypatch.setattr(
    "psutil.net_io_counters",
    lambda: values[1]
  )
  monkeypatch.setattr(time, "monotonic_ns", lambda: values[1].time)
  ns.poll()

  actual_sent, actual_recv = ns.get_current_speed()
  expect_sent, expect_recv = 100,100

  assert actual_sent == expect_sent, \
    f"poll 1 failed (send), expected: {expect_sent}, received {actual_sent}"
  assert actual_recv == expect_recv, \
    f"poll 1 failed (recv), expected: {expect_recv}, received {actual_recv}"

  # second poll, sent 50 B/s, recv 0 B/s
  monkeypatch.setattr(
    "psutil.net_io_counters",
    lambda: values[2]
  )
  monkeypatch.setattr(time, "monotonic_ns", lambda: values[2].time)
  ns.poll()

  actual_sent, actual_recv = ns.get_current_speed()
  expect_sent, expect_recv = 50,0

  assert actual_sent == expect_sent, \
    f"poll 2 failed (send), expected: {expect_sent}, received {actual_sent}"
  assert actual_recv == expect_recv, \
    f"poll 2 failed (recv), expected: {expect_recv}, received {actual_recv}"

