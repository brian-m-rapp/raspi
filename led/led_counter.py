import RPi.GPIO as GPIO
import time
import sys

class LED:
    GPIO_PINS = [2, 3, 5, 7, 8, 10, 11, 12, 13, 15, 16, 18, 22, 29, 31, 32, 33, 35, 36, 37, 38, 40]

    def __init__(self, pin):
        if pin in self.GPIO_PINS:
            self.pin = pin
            GPIO.setup(self.pin, GPIO.OUT)
        else:
            raise ValueError(f'Pin {pin} is not a valid GPIO pin. Provide a value in {self.GPIO_PINS}')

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
GPIO.setwarnings(False)     # disable warnings if cleanup is call before any pins have been configured

digits = 5
led_pins = {0:16, 1:15, 2:13, 3:12, 4:11}

# Initialize each led
leds = {}
for k in led_pins:
    try:
        leds[k] = LED(led_pins[k])
    except ValueError:
        print(f'Pin {led_pins[k]} is not a valid GPIO pin')
        GPIO.cleanup()
        sys.exit(1)

value = 0
for i in range(32):
    # display the current value on the LEDs
    print(f'Value: {value}')
    for b in range(digits):
        digit_val = value & (1 << b)
        leds[b].set_state(digit_val)

    time.sleep(.5)
    value += 1

GPIO.cleanup()
