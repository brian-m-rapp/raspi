import RPi.GPIO as GPIO
import time

led_pins = [11, 12, 13, 15, 16] # pins for LEDs ordered from most to least significant digit
GPIO.cleanup()              # reset GPIO board
GPIO.setmode(GPIO.BOARD)    # use GPIO pin numbers for addressing
GPIO.setup(led_pins, GPIO.OUT)  # Initialize the output pins

for value in range(32):
    bits = [((value >> b)) & 1 for b in range(len(led_pins))]   # create a list containing the 5 bit values
    print(f'({value}): {value:05b}')
    GPIO.output(led_pins, bits)
    time.sleep(1)

GPIO.cleanup()