from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from urandom import randint

hub = PrimeHub()
goalkeeper = Motor(port=Port.F)
sensor = ForceSensor(port=Port.E)

while True:
    if sensor.pressed():
        while True:
            goalkeeper.run_angle(randint(400, 750), randint(0, 900))
            goalkeeper.run_angle(randint(400, 750), -int(randint(0, 900)))
    else:
        wait(10)
