import time
from plyer import notification

def water_remainder():
    while True:
        notification.notify(
            title="Drink Water Reminder for Ankit",
            message="It's time to drink water!",
            timeout=10
        )
        time.sleep(3600)

water_remainder()
