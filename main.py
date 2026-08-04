#!/usr/bin/env python3
"""
Executable entrypoint script for gmaps_lead_auditor.
"""

import asyncio
import sys
from gmaps_lead_auditor.cli import run_cli

if __name__ == "__main__":
    try:
        asyncio.run(run_cli())
    except KeyboardInterrupt:
        print("\nProcess interrupted by user.")
        sys.exit(0)
