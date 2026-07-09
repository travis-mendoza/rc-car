"""
Phase 3 prep — Controller Stick Readout
----------------------------------------
Reads a USB game controller (Xbox/PlayStation, or most generic HID gamepads)
and prints live stick-axis values to the console.

This is a standalone diagnostic step BEFORE wiring controller input into the
Bluetooth serial command path. Run this first to confirm:
  - The OS/driver sees the controller
  - Axis indices match what you expect (left stick X/Y, right stick X/Y)
  - Deadzone behavior is sane before you map it to motor PWM values

Requires: pip install pygame
"""

import sys
import time

import pygame

DEADZONE = 0.05# ignore stick noise near center
PRINT_INTERVAL_S = 0.1  # throttle console output so it's readable


def get_joystick():
    """Return the first connected joystick, or None if none is found."""
    pygame.joystick.init()

    if pygame.joystick.get_count() == 0:
        return None

    joystick = pygame.joystick.Joystick(0)
    joystick.init()
    return joystick


def apply_deadzone(value: float, deadzone: float = DEADZONE) -> float:
    """Clamp small stick noise around center to exactly 0.0."""
    if abs(value) < deadzone:
        return 0.0
    return value


def format_axes(joystick) -> str:
    """Build a readable string of all current axis values."""
    axis_count = joystick.get_numaxes()
    parts = []

    for axis_index in range(axis_count):
        raw_value = joystick.get_axis(axis_index)
        clean_value = apply_deadzone(raw_value)
        parts.append(f"axis{axis_index}={clean_value:+.2f}")

    return "  ".join(parts)


def main():
    pygame.init()

    joystick = get_joystick()
    if joystick is None:
        print("No controller detected. Plug in a USB controller and try again.")
        sys.exit(1)

    print(f"Connected: {joystick.get_name()}")
    print(f"Axes: {joystick.get_numaxes()}  Buttons: {joystick.get_numbuttons()}")
    print("Reading stick input. Press Ctrl+C to stop.\n")

    last_print_time = 0.0

    try:
        while True:
            # pygame needs its event queue pumped to refresh axis state
            pygame.event.pump()

            now = time.time()
            if now - last_print_time >= PRINT_INTERVAL_S:
                print(format_axes(joystick))
                last_print_time = now

    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
