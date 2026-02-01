#!/usr/bin/env python

import click
from flasktoy.tools.status.command import uptime, cpu_usage


@click.group()
def cli():
    """A command-line tool for general utilities and database management."""
    pass


@cli.group()
def tools():
    """Various utility tools."""
    pass


tools.add_command(uptime, name="uptime")
tools.add_command(cpu_usage, name="cpu-usage")
