#!/usr/bin/env python3

import RPi.GPIO as GPIO
import time
import subprocess
import sys

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(31,GPIO.OUT)
GPIO.setup(33,GPIO.IN)

GPIO.output(31,GPIO.LOW)
 
def shutdown_system(channels):
    subprocess.run(["sync"], check=False)
    time.sleep(1)
    subprocess.run(["shutdown", "-h", "now"], check=False)
    sys.exit()


GPIO.add_event_detect(33,GPIO.RISING,callback=shutdown_system)

while True:
    time.sleep(1)
