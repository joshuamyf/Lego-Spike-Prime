from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()
spinner = Motor(port=Port.A)
speed = 100

while True:
    spinner.run(speed)
    if Button.LEFT in hub.buttons.pressed():
        while Button.LEFT in hub.buttons.pressed():
            wait(10)
        if speed > -1400:
            speed -= 50
        else:
            speed += 0
    if Button.RIGHT in hub.buttons.pressed():
        while Button.RIGHT in hub.buttons.pressed():
            wait(10)
        if speed < 1400:
            speed += 50
        else:
            speed += 0
    if Button.BLUETOOTH in hub.buttons.pressed():
        speed = 0
        

