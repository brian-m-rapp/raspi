import RPi.GPIO as GPIO
import time
import termios
import sys

GPIO.setwarnings(False)
GPIO.cleanup()
GPIO.setmode(GPIO.BOARD)

input_pin = 40
GPIO.setup(input_pin, GPIO.IN)

# Save original terminal settings
fd = sys.stdin.fileno()
old_settings = termios.tcgetattr(fd)

# Create new settings with ECHOCTL disabled
new_settings = termios.tcgetattr(fd)
new_settings[3] = new_settings[3] & ~termios.ECHOCTL
termios.tcsetattr(fd, termios.TCSADRAIN, new_settings)

while True:
    try:
        readVal = GPIO.input(input_pin)
        print(readVal)
        time.sleep(1)
    except KeyboardInterrupt:
        print('Exiting')
        break

termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
GPIO.cleanup()
