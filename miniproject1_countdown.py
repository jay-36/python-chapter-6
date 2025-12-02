# Mini Project – Countdown Timer (with 1-second gap)
# Goal:
# Print a countdown before something “exciting” 
# happens (like “Launching...” or “Happy New Year!”).
# Concepts Used: for loop, range(), and the time module.
import time
count = int(input("Enter the countdown start number: "))
def countdown_timer(count):
    for i in range(count, 0, -1):
        print(i)
        time.sleep(1)  # Wait for 1 second
    print("Launching...")
countdown_timer(5)