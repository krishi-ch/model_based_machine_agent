import random

from src.models.machine_state import MachinePercept


class IndustrialMachine:
    """
    Simulates an industrial machine.

    In a real factory, these values would come from
    physical sensors. Here, we simulate them using Python.
    """

    def __init__(self):
        self.temperature = 60.0
        self.vibration = 20.0
        self.pressure = 50.0
        self.load = 50.0

        self.step_count = 0
        self.mode = "normal"

    def set_mode(self, mode: str):
        """
        Change the simulated machine condition.
        """

        valid_modes = {
            "normal",
            "overheating",
            "cooling",
            "vibration_fault",
            "pressure_fault",
            "overload",
        }

        if mode not in valid_modes:
            raise ValueError(
                f"Invalid mode: {mode}. "
                f"Choose from: {', '.join(valid_modes)}"
            )

        self.mode = mode

    def update(self):
        """
        Simulate one time step of the machine.
        """

        self.step_count += 1

        if self.mode == "normal":
            self._normal_behavior()

        elif self.mode == "overheating":
            self._overheating_behavior()

        elif self.mode == "cooling":
            self._cooling_behavior()

        elif self.mode == "vibration_fault":
            self._vibration_fault_behavior()

        elif self.mode == "pressure_fault":
            self._pressure_fault_behavior()

        elif self.mode == "overload":
            self._overload_behavior()

        return self.get_percept()

    def _normal_behavior(self):
        self.temperature += random.uniform(-1.0, 1.0)
        self.vibration += random.uniform(-2.0, 2.0)
        self.pressure += random.uniform(-1.0, 1.0)
        self.load += random.uniform(-3.0, 3.0)

        self.temperature = max(40, min(self.temperature, 85))
        self.vibration = max(5, min(self.vibration, 60))
        self.pressure = max(35, min(self.pressure, 65))
        self.load = max(20, min(self.load, 80))

    def _overheating_behavior(self):
        self.temperature += random.uniform(3.0, 6.0)
        self.vibration += random.uniform(-1.0, 2.0)
        self.pressure += random.uniform(-1.0, 1.0)
        self.load += random.uniform(-1.0, 2.0)

    def _cooling_behavior(self):
        self.temperature -= random.uniform(3.0, 6.0)
        self.vibration += random.uniform(-1.0, 1.0)
        self.pressure += random.uniform(-1.0, 1.0)
        self.load -= random.uniform(0.0, 2.0)

        self.temperature = max(40, self.temperature)

    def _vibration_fault_behavior(self):
        self.temperature += random.uniform(1.0, 2.0)
        self.vibration += random.uniform(5.0, 10.0)
        self.pressure += random.uniform(-1.0, 1.0)
        self.load += random.uniform(-1.0, 2.0)

    def _pressure_fault_behavior(self):
        self.temperature += random.uniform(1.0, 3.0)
        self.vibration += random.uniform(1.0, 3.0)
        self.pressure += random.uniform(-8.0, -4.0)
        self.load += random.uniform(-1.0, 1.0)

    def _overload_behavior(self):
        self.temperature += random.uniform(2.0, 4.0)
        self.vibration += random.uniform(2.0, 4.0)
        self.pressure += random.uniform(-2.0, 2.0)
        self.load += random.uniform(4.0, 8.0)

        self.load = min(self.load, 100)

    def get_percept(self) -> MachinePercept:
        """
        Return the current sensor readings as a percept.
        """

        return MachinePercept(
            temperature=round(self.temperature, 2),
            vibration=round(self.vibration, 2),
            pressure=round(self.pressure, 2),
            load=round(self.load, 2),
        )