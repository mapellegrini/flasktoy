#!/usr/bin/env python


def get_uptime() -> int:
    """
    Returns the system uptime in seconds
    """
    with open("/proc/uptime", "r") as f:
        uptime_seconds = float(f.readline().split()[0])
    return uptime_seconds
