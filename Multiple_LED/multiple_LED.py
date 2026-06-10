from gpiozero import LED
import time

led1 = LED(17)
led2 = LED(27)
led3 = LED(22)

led_list = [led1, led2, led3]
led_index = 0

for i in led_list:
    
        i.on()
        time.sleep(1)
        i.off()
        time.sleep(1)
    
'''
while True:
    led1.on()
    led2.on()
    led3.on()
    time.sleep(1)
    led1.off()
    led2.off()
    led3.off()
    time.sleep(1)
    '''