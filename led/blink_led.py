import RPi.GPIO as GPIO
import sys
import time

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
                    
if __name__ == '__main__':
    while True:
        GPIO.cleanup()              # reset GPIO board
        GPIO.setmode(GPIO.BOARD)    # use GPIO pin numbers for addressing

        while True:
            try:
                pin = int(input('GPIO pin to use for the LED: '))
            except ValueError:
                print('Value must be an integer')
            except KeyboardInterrupt:
                GPIO.cleanup()
                sys.exit(0)
            else:
                if pin not in LED.GPIO_PINS:
                    print(f'Pin must be in {LED.GPIO_PINS}')
                else:
                    break

        while True:
            try:
                period = float(input('Blink period in seconds: '))
            except ValueError:
                print('Blink period must be a floating point value')
            except KeyboardInterrupt:
                GPIO.cleanup()
                sys.exit(0)
            else:
                break

        led = LED(pin)
        led.blink(period)
