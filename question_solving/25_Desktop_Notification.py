import time

from plyer import notification

while True:
    notification.notify(title="Please drink some water",message="You have to drink some water every 1 hours.")
    time.sleep(10) # It will notify on desktop notification on every 10 sec.