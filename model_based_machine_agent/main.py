import time

from src.agent.model_based_agent import ModelBasedReflexAgent
from src.environment.machine import IndustrialMachine
from src.utils.display import (
    print_header,
    print_percept,
    print_internal_state,
    print_decision,
)


def show_menu():
    print("\n")
    print("=" * 50)
    print("SELECT MACHINE CONDITION")
    print("=" * 50)

    print("1. Normal operation")
    print("2. Overheating")
    print("3. Cooling / recovery")
    print("4. Vibration fault")
    print("5. Pressure fault")
    print("6. Machine overload")
    print("7. Show internal state")
    print("8. Exit")


def run_simulation(machine, agent):
    """
    Run one cycle of the agent.
    """

    # 1. Environment produces a new situation.
    percept = machine.update()

    # 2. Agent observes the situation and
    #    updates its internal model.
    agent.perceive_and_update(percept)

    # 3. Agent applies its reflex rules.
    action = agent.decide(percept)

    # 4. Display everything.
    print_percept(percept)
    print_internal_state(agent.get_internal_state())
    print_decision(action)


def main():

    machine = IndustrialMachine()
    agent = ModelBasedReflexAgent()

    print_header()

    while True:

        show_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            machine.set_mode("normal")
            print("\nMachine mode changed to NORMAL.")

        elif choice == "2":
            machine.set_mode("overheating")
            print("\nMachine mode changed to OVERHEATING.")

        elif choice == "3":
            machine.set_mode("cooling")
            print("\nMachine mode changed to COOLING.")

        elif choice == "4":
            machine.set_mode("vibration_fault")
            print("\nMachine mode changed to VIBRATION FAULT.")

        elif choice == "5":
            machine.set_mode("pressure_fault")
            print("\nMachine mode changed to PRESSURE FAULT.")

        elif choice == "6":
            machine.set_mode("overload")
            print("\nMachine mode changed to OVERLOAD.")

        elif choice == "7":
            print_internal_state(agent.get_internal_state())
            continue

        elif choice == "8":
            print("\nExiting agent...")
            break

        else:
            print("\nInvalid choice.")
            continue

        print("\nRunning agent...")
        time.sleep(1)

        run_simulation(machine, agent)


if __name__ == "__main__":
    main()