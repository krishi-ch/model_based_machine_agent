from dataclasses import dataclass, field
from typing import List


@dataclass
class MachinePercept:
    """
    Represents what the agent currently observes
    from the industrial machine.
    """

    temperature: float
    vibration: float
    pressure: float
    load: float


@dataclass
class InternalState:
    """
    Internal model maintained by the Model-Based Reflex Agent.

    The agent remembers previous machine conditions
    and uses them to understand how the machine is changing.
    """

    previous_temperature: float | None = None
    previous_vibration: float | None = None
    previous_pressure: float | None = None
    previous_load: float | None = None

    temperature_trend: str = "UNKNOWN"
    vibration_trend: str = "UNKNOWN"
    pressure_trend: str = "UNKNOWN"
    load_trend: str = "UNKNOWN"

    machine_status: str = "NORMAL"

    consecutive_warning_readings: int = 0
    consecutive_critical_readings: int = 0

    history: List[MachinePercept] = field(default_factory=list)