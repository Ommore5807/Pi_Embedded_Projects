from gpiozero import LED
import time

led = LED(17)

user_choice = int(input(""))

if user_choice == 0:
    led.off()
elif user_choice == 1:
     led.on()
else:
    print("type 0 or 1" )
    exit