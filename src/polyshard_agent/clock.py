"""Two clocks: physical timestamps with uncertainty; an optional 40 Hz geometric cycle.
The geometric cycle is scheduling metadata, not a replacement for NTP/PTP or UTC.
"""
from dataclasses import dataclass
import time
TICK_NS=25_000_000 # 40Hz, configurable in production
@dataclass(frozen=True)
class ClockStamp:
    epoch_ns:int
    monotonic_ns:int
    uncertainty_ns:int
    authority:str
    tick_index:int
    cycle_step:int
    phase_3:int

def stamp(epoch_ns=None, *, uncertainty_ns=1_000_000, authority='system-unverified'):
    now=time.time_ns() if epoch_ns is None else epoch_ns
    tick=now//TICK_NS
    return ClockStamp(now,time.monotonic_ns(),uncertainty_ns,authority,tick,tick%8,tick%3)
