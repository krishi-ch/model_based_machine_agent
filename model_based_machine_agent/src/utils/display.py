from src.models.machine_state import MachinePercept, InternalState


def print_header():
    print("\n" + "=" * 70)
    print("       INDUSTRIAL MACHINE HEALTH MONITORING AGENT")
    print("             MODEL-BASED REFLEX AGENT")
    print("=" * 70)


def print_percept(percept: MachinePercept):
    print("\nCURRENT PERCEPT")
    print("-" * 30)

    print(f"Temperature : {percept.temperature:>7.2f} °C")
    print(f"Vibration   : {percept.vibration:>7.2f}")
    print(f"Pressure    : {percept.pressure:>7.2f}")
    print(f"Load        : {percept.load:>7.2f}%")


def print_internal_state(state: InternalState):
    print("\nINTERNAL STATE / WORLD MODEL")
    print("-" * 30)

    previous_temp = (
        f"{state.previous_temperature:.2f} °C"
        if state.previous_temperature is not None
        else "N/A"
    )

    previous_vibration = (
        f"{state.previous_vibration:.2f}"
        if state.previous_vibration is not None
        else "N/A"
    )

    previous_pressure = (
        f"{state.previous_pressure:.2f}"
        if state.previous_pressure is not None
        else "N/A"
    )

    previous_load = (
        f"{state.previous_load:.2f}%"
        if state.previous_load is not None
        else "N/A"
    )

    print(f"Previous Temperature : {previous_temp}")
    print(f"Temperature Trend    : {state.temperature_trend}")

    print(f"Previous Vibration   : {previous_vibration}")
    print(f"Vibration Trend      : {state.vibration_trend}")

    print(f"Previous Pressure    : {previous_pressure}")
    print(f"Pressure Trend       : {state.pressure_trend}")

    print(f"Previous Load        : {previous_load}")
    print(f"Load Trend           : {state.load_trend}")

    print(f"Machine Status       : {state.machine_status}")

    print(
        f"Warning Readings     : "
        f"{state.consecutive_warning_readings}"
    )

    print(
        f"Critical Readings    : "
        f"{state.consecutive_critical_readings}"
    )


def print_decision(action: str):
    print("\nAGENT DECISION")
    print("-" * 30)

    if action == "EMERGENCY SHUTDOWN":
        print("!!! EMERGENCY SHUTDOWN !!!")

    elif action.startswith("REDUCE"):
        print(f"WARNING → {action}")

    elif action == "CHECK PRESSURE SYSTEM":
        print(f"WARNING → {action}")

    elif action == "CONTINUE MONITORING":
        print("RECOVERY → Continue monitoring")

    else:
        print(f"NORMAL → {action}")