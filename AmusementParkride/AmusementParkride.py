from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

ride = Motor(port=Port.F)
speed = 100

ride.run_target(1000, 0)
while Button.BLUETOOTH not in hub.buttons.pressed():
    wait(10)
while Button.BLUETOOTH in hub.buttons.pressed():
    wait(10)
ride.run_target(360, -45)
while Button.BLUETOOTH not in hub.buttons.pressed():
    wait(10)
while Button.BLUETOOTH in hub.buttons.pressed():
    wait(10)
ride.run_target(360, -90)
while Button.BLUETOOTH not in hub.buttons.pressed():
    wait(10)
while Button.BLUETOOTH in hub.buttons.pressed():
    wait(10)
ride.run_target(360, -135)
while Button.BLUETOOTH not in hub.buttons.pressed():
    wait(10)
while Button.BLUETOOTH in hub.buttons.pressed():
    wait(10)
ride.run_target(360, -180)
while Button.BLUETOOTH not in hub.buttons.pressed():
    wait(10)
while Button.BLUETOOTH in hub.buttons.pressed():
    wait(10)
ride.run_target(360, -225)
while Button.BLUETOOTH not in hub.buttons.pressed():
    wait(10)
while Button.BLUETOOTH in hub.buttons.pressed():
    wait(10)
ride.run_target(360, -270)
while Button.BLUETOOTH not in hub.buttons.pressed():
    wait(10)
while Button.BLUETOOTH in hub.buttons.pressed():
    wait(10)
ride.run_target(360, -315)
while Button.BLUETOOTH not in hub.buttons.pressed():
    wait(10)
while Button.BLUETOOTH in hub.buttons.pressed():
    wait(10)
ride.run_target(360, -360)
while True:
    ride.run(speed)
    if Button.LEFT in hub.buttons.pressed():
        while Button.LEFT in hub.buttons.pressed():
            wait(10)
        if speed > -1000:
            speed -= 50
        else:
            speed += 0
    elif Button.RIGHT in hub.buttons.pressed():
        while Button.RIGHT in hub.buttons.pressed():
            wait(10)
        if speed < 1000:
            speed += 50
        else:
            speed += 0
    elif Button.BLUETOOTH in hub.buttons.pressed():
        speed = 0
    else:
        wait(10)





