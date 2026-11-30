"""Template for launching Nav2 with this repo's parameters.

Exercise N1/N2/N3:
1. Start robot simulation and sensors first.
2. Confirm TF and topics.
3. Start localization and Nav2.
4. Send goals and record success/failure.
"""
from launch import LaunchDescription


def generate_launch_description():
    # TODO(N1): wiring depends on the chosen simulator/robot package.
    # Keep it explicit: map_server, AMCL, planner, controller, BT navigator.
    return LaunchDescription([])
