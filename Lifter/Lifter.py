from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

lifting = Motor(port=Port.C)
left = Motor(port=Port.B)
right = Motor(port=Port.D)
sensor = UltrasonicSensor(port=Port.A)

while True:
    if Button.LEFT in hub.buttons.pressed():
        while Button.LEFT in hub.buttons.pressed():
            left.run_angle(360, -90, wait=False)
            right.run_angle(360, 90)
            lifting.run_angle(360,160)