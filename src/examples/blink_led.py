def main(pin: int = 17, simulate: bool = False):
    """Blink an LED on the given GPIO pin. Use `simulate=True` if not on Pi."""
    try:
        if simulate:
            print(f"Simulating LED blink on pin {pin}")
            for i in range(3):
                print('LED ON')
                print('LED OFF')
            return

        from gpiozero import LED
        from time import sleep
        led = LED(pin or 17)
        print(f'Blinking LED on GPIO {pin or 17} (ctrl-C to stop)')
        while True:
            led.on()
            sleep(0.5)
            led.off()
            sleep(0.5)
    except KeyboardInterrupt:
        print('Stopped')
    except Exception as e:
        print('Error:', e)
