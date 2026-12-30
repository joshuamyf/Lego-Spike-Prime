from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
push_ups = Motor(port=Port.A)
sensor = UltrasonicSensor(port=Port.F)

count = 0
push_ups.run_target(360, 0)
while True:
    push_ups.run_target(30000000, 90)
    push_ups.run_target(11000, 0)
    count += 1
    hub.speaker.beep(68, 0.2)
    hub.display.number(count)

