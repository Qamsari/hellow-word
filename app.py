# write simpell loop for print time every one second
# add gracefull shoutdown on keyboard interrupt
# use asyncio   for loop

import asyncio
import time


async def print_time_every_second():
    while True:
        print(time.strftime("%H:%M:%S", time.localtime()))
        await asyncio.sleep(1)

if __name__ == "__main__":
    try:
        asyncio.run(print_time_every_second())
    except KeyboardInterrupt:
        print("\nGraceful shutdown on keyboard interrupt.")
        exit(0)
