from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
mover = Motor(port=Port.C)
left_wheel = Motor(port=Port.E)
right_wheel = Motor(port=Port.A)
sensor = ForceSensor(port=Port.D)

while True:
    mover.run_target(360, 0)
    if sensor.pressed():
        left_wheel.stop()
        right_wheel.stop()
    elif Button.LEFT in hub.buttons.pressed():
        left_wheel.run(360)
        right_wheel.run(720)
    elif Button.RIGHT in hub.buttons.pressed():
        left_wheel.run(-360)
        right_wheel.run(-720)
    elif Button.BLUETOOTH in hub.buttons.pressed():
        left_wheel.run(360)
        right_wheel.run(-360)
    else:
        left_wheel.run(-360)
        right_wheel.run(360)
