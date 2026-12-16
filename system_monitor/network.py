import psutil
import time
from collections import OrderedDict
from itertools import islice

class NetworkStats:
  """Network class to store historic network speeds or get network speeds
  
  Attributes:
    history_recv (OrderedDict[int,int]):  dictionary of monotonic time (ns) of
                                          when a measurement was taken and
                                          bytes received at time
    history_sent (OrderedDict[int,int]):  dictionary of monotonic time (ns) of
                                          when a measurement was taken and
                                          bytes sent at time
  """

  history_recv : OrderedDict[int,int]
  history_sent : OrderedDict[int,int]

  def __init__(self: NetworkStats):
    """Initiate fields of NetworkStats including taking initial reading
    """

    t: int = time.monotonic_ns()
    counters = psutil.net_io_counters()
    self._history_recv: dict[int,int] = dict()
    self._history_sent: dict[int,int] = dict()
    self._history_recv[t] = counters.bytes_recv
    self._history_sent[t] = counters.bytes_sent

  def poll(self: NetworkStats) -> None:
    """Updates values stored in NetworkStats

    Appends current values of bytes_sent and bytes_recv to the _history_sent
    and _history_recv dictionaries in an instance of NetworkStats
    """
    t: int = time.monotonic_ns()
    counters = psutil.net_io_counters()
    self._history_recv[t] = counters.bytes_recv
    self._history_sent[t] = counters.bytes_sent

  @staticmethod
  def __calculate_speed(history: OrderedDict[int,int]) -> int:
    """Calculates bytes per second from the latest two entries in array"""
    (t_2, bytes_2), (t_1, bytes_1) = islice(reversed(history.items()), 2)

    delta_time = t_2 - t_1
    delta_val = bytes_2 - bytes_1

    return delta_val * 10**9 // delta_time


  def get_current_speed(self: NetworkStats,
      no_update: bool = False) -> tuple[int,int]:
    """Returns current network usage
    
    By default function runs polls poll on instance of NetworkStats, before
    dividing difference in value taken and previous value taken by difference
    in time 

    Args:
      no_update (bool) = False: Set to true, method will not take a new
                                measurement

    Returns:
      tuple[sent(int), received(int)]:  returned tuple will contain network
                                        usage (sent,received) as integers
    """

    if not no_update:
      self.poll()

    recv_speed: int = self.__calculate_speed(self._history_recv)
    sent_speed: int = self.__calculate_speed(self._history_sent)

    return sent_speed, recv_speed
  
  