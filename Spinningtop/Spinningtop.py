from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

carry = Motor(port=Port.A)
spinner = Motor(port=Port.C)
sensor = ForceSensor(port=Port.E)

while True:
    if Button.LEFT in hub.buttons.pressed():
        while Button.LEFT in hub.buttons.pressed():
            wait(10)
        spinner.run(1000000000)
    if Button.RIGHT in hub.buttons.pressed():
        while Button.RIGHT in hub.buttons.pressed():
            wait(10)
        carry.run_target(1000000, 90)
        spinner.stop()

