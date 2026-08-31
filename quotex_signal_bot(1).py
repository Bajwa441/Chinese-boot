"""
1-Minute UP/DOWN Signal Bot
Educational/demo signal generator only.
It does NOT place trades or log into Quotex.
"""

import time
import random
from datetime import datetime

def get_signal():
    # Demo signal logic. Replace this with your own market-data/indicator source.
    rsi = random.randint(25, 75)
    momentum = random.choice(["UP", "DOWN", "FLAT"])

    if rsi < 35 and momentum == "UP":
        return "UP"
    if rsi > 65 and momentum == "DOWN":
        return "DOWN"
    if momentum == "FLAT":
        return "WAIT"

    return momentum

def main():
    print("=== 1-Minute Signal Bot ===")
    print("Demo mode: no real trades are placed.\n")

    while True:
        now = datetime.now().strftime("%H:%M:%S")
        signal = get_signal()

        print(f"[{now}] Signal: {signal}")

        # Check once per minute.
        time.sleep(60)

if __name__ == "__main__":
    main()
