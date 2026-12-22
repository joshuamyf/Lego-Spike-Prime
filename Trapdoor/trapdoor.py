from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

top = Motor(port=Port.C)
down = Motor(port=Port.A)
sensor = ForceSensor(port=Port.B)

while not sensor.pressed():
    wait(10)
top.run_target(360, -45, wait=False)
down.run_target(360, -45)
