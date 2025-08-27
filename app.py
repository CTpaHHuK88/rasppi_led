from gpiozero import LED
from time import sleep
import logging

logging.basicConfig(
    level=logging.INFO, 
    filename="py_log.log",
    filemode="a",
    format="%(asctime)s %(levelname)s %(message)s")
logging.info("Запуск программы")

class PinMode():
    def __init__(self, led):
        self.l = LED(led)        

    def ledon(self):
        self.l.on()
        sleep(1)
    def ledoff(self):
        self.l.off()
        sleep(1)

pin_led = PinMode(26)

while True:
    try:
        pin_led.ledon()
        pin_led.ledoff()
    except NameError as err:
        logging.error(err,exc_info=True)


