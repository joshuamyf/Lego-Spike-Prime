from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
mover = Motor(port=Port.C)
spinner = Motor(port=Port.B)
while True:
    mover.run_target(500, 45)
    mover.run_target(500, -45)
    spinner.run(500)

    
