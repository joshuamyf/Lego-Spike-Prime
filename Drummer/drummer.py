from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

left = Motor(port=Port.A)
eye =  UltrasonicSensor(port=Port.C)
right = Motor(port=Port.B)

left.run_target(360, 0)
right.run_target(360, 0)

while True:
    if Button.LEFT in hub.buttons.pressed():
        left.run_target(10000, -82)
        left.run_target(5000, 0)
        right.run_target(5000, 82)
        right.run_target(50000, 0)
    elif Button.RIGHT in hub.buttons.pressed():
        left.run_target(10000, -82)
        left.run_target(5000, 0)
        right.run_target(5000, 82)
        right.run_target(50000, 0)
        left.run_target(5000, -82, wait=False)
        right.run_target(5000, 82)
        left.run_target(5000, 0, wait=False)
        right.run_target(5000, 0)
    elif Button.BLUETOOTH in hub.buttons.pressed():
        left.run_target(5000, -82, wait=False)
        right.run_target(5000, 82)
        left.run_target(5000, 0, wait=False)
        right.run_target(5000, 0)
        left.run_target(10000, -82)
        left.run_target(5000, 0)
        right.run_target(5000, 82)
        right.run_target(50000, 0)
        left.run_target(10000, -82)
        left.run_target(5000, 0)
        wait(500)
        right.run_target(5000, 82)
        right.run_target(50000, 0)
    else:
        wait(10)


        
        
    