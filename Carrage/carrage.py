from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.parameters import Button, Direction, Port
from pybricks.tools import wait

hub = PrimeHub()

left = Motor(port=Port.E)
right = Motor(port=Port.A)
swiper = Motor(port=Port.C)

while Button.LEFT not in hub.buttons.pressed():
    wait(10)
while Button.LEFT in hub.buttons.pressed():
    wait(10)
left.run_angle(360, -1400, wait=False)
right.run_angle(360, 1400)
while Button.LEFT not in hub.buttons.pressed():
    wait(10)
while Button.LEFT in hub.buttons.pressed():
    wait(10)
left.run_angle(360, -115, wait=False)
right.run_angle(360, -115)
left.run_angle(360, -575, wait=False)
right.run_angle(360, 575)
swiper.run_angle(360, -90)
swiper.run_angle(100000, 180)
left.run_angle(360, 575, wait=False)
right.run_angle(360, -575)
while Button.LEFT not in hub.buttons.pressed():
    wait(10)
while Button.LEFT in hub.buttons.pressed():
    wait(10)
left.run_angle(360, -1400, wait=False)
right.run_angle(360, 1400)