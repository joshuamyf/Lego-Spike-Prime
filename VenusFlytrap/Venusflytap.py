from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

clapper = Motor(port=Port.A)
sensor = ForceSensor(port=Port.C)

while True:
    if sensor.pressed():
        clapper.run_target(10000000, -60)
        wait(10000)
        clapper.run_target(200, 90)

