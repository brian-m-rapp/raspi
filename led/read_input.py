import RPi.GPIO as GPIO
import time

GPIO.setwarnings(False)
GPIO.cleanup()
GPIO.setmode(GPIO.BOARD)

input_pin = 40
GPIO.setup(input_pin, GPIO.IN)

while True:
    try:
        readVal = GPIO.input(input_pin)
        print(readVal)
        time.sleep(1)
    except KeyboardInterrupt:
        print('Exiting')
        break

GPIO.cleanup()
