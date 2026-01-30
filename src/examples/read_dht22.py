def main(pin: int = 4, simulate: bool = False):
    """Read DHT22 sensor and print temperature/humidity. Use `simulate=True` if not on Pi."""
    if simulate:
        import random
        t = 20.0 + random.random() * 5
        h = 40.0 + random.random() * 20
        print(f"Simulated temperature: {t:.1f}°C, humidity: {h:.1f}%")
        return

    try:
        import board
        import adafruit_dht
        dht = adafruit_dht.DHT22(board.D4 if pin is None else getattr(board, f'GPIO{pin}') )
        t = dht.temperature
        h = dht.humidity
        print(f"Temperature: {t} °C, Humidity: {h} %")
    except Exception as e:
        print('Error reading DHT22:', e)
