import RPi.GPIO as GPIO
import time
import sys

class LED:
    GPIO_PINS = [2, 3, 5, 7, 8, 10, 11, 12, 13, 15, 16, 18, 22, 29, 31, 32, 33, 35, 36, 37, 38, 40]

    def __init__(self, pin):
        self.pin = pin
        GPIO.setup(self.pin, GPIO.OUT)

    def set_state(self, state):
        GPIO.output(self.pin, state)

    def get_state(self):
        return GPIO.input(self.pin)

    def toggle_state(self):
        GPIO.output(self.pin, not self.get_state())

    def blink(self, period):
        while True:
            try:
                GPIO.output(self.pin, not self.get_state())
                time.sleep(period)
            except KeyboardInterrupt:
                GPIO.cleanup()
                break

GPIO.cleanup()              # reset GPIO board
GPIO.setmode(GPIO.BOARD)    # use GPIO pin numbers for addressing

digits = 5
led_pins = {0:11, 1:12, 2:13, 3:15, 4:16}

# Initialize each led
leds = {}
for k in led_pins:
    if led_pins[k] in LED.GPIO_PINS:
        leds[k] = LED(led_pins[k])
    else:
        print(f'Pin {led_pins[k]} is not a valid control pin')
        GPIO.cleanup()
        sys.exit(1)

value = 0
for i in range(64):
    # display the current value on the LEDs
    print(f'Value: {value}')
    for b in range(digits):
        digit_val = value & (1 << b)
        leds[b].set_state(digit_val)

    time.sleep(2)
    value += 1

GPIO.cleanup()
