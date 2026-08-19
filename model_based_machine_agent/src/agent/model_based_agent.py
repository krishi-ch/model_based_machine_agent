from src.models.machine_state import MachinePercept, InternalState


class ModelBasedReflexAgent:
    """
    Model-Based Reflex Agent for industrial machine monitoring.

    Architecture:

        Current Percept
              +
        Internal State
              ↓
        Update Internal Model
              ↓
        Reflex Rules
              ↓
            Action
    """

    def __init__(self):
        self.state = InternalState()

    def perceive_and_update(self, percept: MachinePercept):
        """
        Update the agent's internal model using
        the current percept and previous state.

        THIS IS THE CORE MODEL-BASED PART.
        """

        if self.state.previous_temperature is not None:

            self.state.temperature_trend = self._calculate_trend(
                percept.temperature,
                self.state.previous_temperature
            )

            self.state.vibration_trend = self._calculate_trend(
                percept.vibration,
                self.state.previous_vibration
            )

            self.state.pressure_trend = self._calculate_trend(
                percept.pressure,
                self.state.previous_pressure
            )

            self.state.load_trend = self._calculate_trend(
                percept.load,
                self.state.previous_load
            )

        # Store the current percept in the agent's memory.
        self.state.history.append(percept)

        # Keep only the latest 20 observations.
        if len(self.state.history) > 20:
            self.state.history.pop(0)

        # Current state becomes previous state
        # for the next cycle.
        self.state.previous_temperature = percept.temperature
        self.state.previous_vibration = percept.vibration
        self.state.previous_pressure = percept.pressure
        self.state.previous_load = percept.load

    def decide(self, percept: MachinePercept) -> str:
        """
        Apply model-based reflex rules.

        The rules use:

            Current percept
                    +
            Internal state
                    ↓
                 Action
        """

        # Rule 1: Critical overheating
        if (
            percept.temperature >= 95
            and self.state.temperature_trend == "INCREASING"
        ):
            self.state.consecutive_critical_readings += 1
            self.state.machine_status = "CRITICAL"

            return "EMERGENCY SHUTDOWN"

        # Rule 2: Dangerous temperature trend
        if (
            percept.temperature >= 80
            and self.state.temperature_trend == "INCREASING"
        ):
            self.state.consecutive_warning_readings += 1
            self.state.machine_status = "WARNING"

            return "REDUCE LOAD"

        # Rule 3: High and increasing vibration
        if (
            percept.vibration >= 60
            and self.state.vibration_trend == "INCREASING"
        ):
            self.state.consecutive_warning_readings += 1
            self.state.machine_status = "WARNING"

            return "REDUCE MACHINE SPEED"

        # Rule 4: Low and decreasing pressure
        if (
            percept.pressure <= 35
            and self.state.pressure_trend == "DECREASING"
        ):
            self.state.consecutive_warning_readings += 1
            self.state.machine_status = "WARNING"

            return "CHECK PRESSURE SYSTEM"

        # Rule 5: High and increasing load
        if (
            percept.load >= 90
            and self.state.load_trend == "INCREASING"
        ):
            self.state.consecutive_warning_readings += 1
            self.state.machine_status = "WARNING"

            return "REDUCE MACHINE LOAD"

        # Rule 6: Detect recovery
        if (
            self.state.machine_status == "WARNING"
            and self.state.temperature_trend == "DECREASING"
            and self.state.vibration_trend != "INCREASING"
        ):
            self.state.consecutive_warning_readings = 0
            self.state.machine_status = "RECOVERING"

            return "CONTINUE MONITORING"

        # Rule 7: Normal operation
        self.state.machine_status = "NORMAL"

        return "CONTINUE NORMAL OPERATION"

    @staticmethod
    def _calculate_trend(current: float, previous: float) -> str:
        """
        Compare the current reading with the previous reading.
        """

        difference = current - previous

        if difference > 0.5:
            return "INCREASING"

        if difference < -0.5:
            return "DECREASING"

        return "STABLE"

    def get_internal_state(self) -> InternalState:
        """
        Return the agent's internal model.
        """

        return self.state