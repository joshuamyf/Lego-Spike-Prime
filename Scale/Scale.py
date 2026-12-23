from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

sensor = ForceSensor(port=Port.B)
newton = 0

while True:
    while newton == sensor.force():
        wait(10)
    newton = sensor.force()
    hub.speaker.beep(96, 0.1)
    if newton - 1 < 0:
        hub.display.char("0")
    else:
        hub.display.number(newton - 1)



