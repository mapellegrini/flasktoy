#!/usr/bin/env python

import click
from flasktoy.tools.status.uptime import get_uptime
from flasktoy.tools.status.load import get_cpu_usage_now


@click.command()
def uptime():
    """Get system uptime in seconds."""
    uptime_seconds = get_uptime()
    click.echo(f"Uptime: {uptime_seconds} seconds")


@click.command()
def cpu_usage():
    """Get current CPU usage percentage."""
    cpu_usage_percent = get_cpu_usage_now()
    click.echo(f"CPU Usage: {cpu_usage_percent}%")
