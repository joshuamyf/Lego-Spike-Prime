from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

cranker = Motor(port=Port.A)
wheel = Motor(port=Port.C)
while True:
    if cranker.angle() >= 0 and cranker.angle() < 45:
        wheel.stop()
    elif cranker.angle() >= 45 and cranker.angle() < 100:
        wheel.run(-500)
    elif cranker.angle() < 0 and cranker.angle() > -45:
        wheel.run(500)
    else:
        wheel.run(100000)

