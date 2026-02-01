#!/usr/bin/env python

import os
import psutil


def get_cpu_usage_now():
    load1, _, _ = psutil.getloadavg()
    cpu_usage = (load1 / os.cpu_count()) * 100
    return round(cpu_usage, 2)
