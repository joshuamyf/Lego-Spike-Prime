from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

sensor = UltrasonicSensor(port=Port.D)
mover = Motor(port=Port.B)

while True:
    if sensor.distance() / 10 < 10:
        mover.stop()
        mover.run_angle(400, -765)
        wait(2000)
        mover.run_angle(400, 765)
    else:
        wait(10)
