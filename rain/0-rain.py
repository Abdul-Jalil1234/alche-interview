#!/usr/bin/python3
"""
Module that calculates how much rainwater is retained between walls.
"""


def rain(walls):
    """
    Calculate the amount of rainwater retained after it rains.

    Args:
        walls (list): non-negative integers representing the heights
            of walls of unit width 1.

    Returns:
        int: total number of square units of water retained.
    """
    if not walls:
        return 0

    left = 0
    right = len(walls) - 1
    left_max = 0
    right_max = 0
    water = 0

    while left <= right:
        # The side with the lower maximum limits the water level
        if left_max <= right_max:
            left_max = max(left_max, walls[left])
            water += left_max - walls[left]
            left += 1
        else:
            right_max = max(right_max, walls[right])
            water += right_max - walls[right]
            right -= 1

    return water
