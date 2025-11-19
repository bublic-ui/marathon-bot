
"""Legacy entrypoint kept for backward compatibility."""

import asyncio

from main import run_bot

if __name__ == "__main__":
    asyncio.run(run_bot())
