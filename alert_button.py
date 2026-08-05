import time
import RPi.GPIO as GPIO
import requests
GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

button_pressed = False
while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        response = requests.post("https://api.telegram.org/bot8884840316:AAGnq70DWpZT1ju7Vr93bGTwDCIwmeW2HB0/sendMessage",
		json={"chat_id": "8788277216", "text": "Someone pressed the alert button!"})
        button_pressed = True
    elif GPIO.input(7) == GPIO.LOW:
        button_pressed = False
    time.sleep(0.1)
