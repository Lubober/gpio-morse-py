from gpiozero import LED
from time import sleep
from morse3 import Morse
import sys

def blink(t,led):
    led.on()
    sleep(t)
    led.off()

def text_to_morse(text):
    m = Morse(text)
    m= m.stringToMorse()
    return m

def morse_to_gpio(m):
    led=LED(18)
    for i in m:
        print(i)
        if i==".":
            blink(0.1,led)
        elif i=="-":
            blink(0.3,led)
        else:
            sleep(0.1)
        sleep(0.1)

if __name__ == '__main__':
    
    text = sys.argv[1]

    tm = text_to_morse(text)

    # print(tm)
    morse_to_gpio(tm)





