from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

left = Motor(port=Port.D)
right = Motor(port=Port.C)
sensor = UltrasonicSensor(port=Port.B)

while True:
    if sensor.distance() < 100 and sensor.distance() > 50:
        left.run(-500)
        # wait(1000)
        right.run(500)
    elif sensor.distance() <= 50:
        left.stop()
        right.stop()
    else:
        left.run(500)
        # wait(1000)
        right.run(-500)
