#!/usr/bin/env python
import os
import sys


def main() -> None:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sandbox.settings")

    from django.core.management import execute_from_command_line

    if len(sys.argv) == 1:
        execute_from_command_line(["main.py", "runserver", "0.0.0.0:8000"])
        return

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
