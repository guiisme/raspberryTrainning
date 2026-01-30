# Setup and Hardware Instructions

- Use Raspberry Pi OS (Bullseye or later).
- Enable SSH and optionally VNC from `raspi-config`.
- Enable I2C/SPI if you plan to use sensors that require them: `sudo raspi-config` -> Interfacing Options.
- Install system deps for CircuitPython DHT:

```bash
sudo apt update
sudo apt install -y build-essential python3-dev libgpiod2
```

- Python steps (recommended in a virtualenv):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Safety:
- Always power off the Pi before wiring GPIO pins.
- Use current-limiting resistors for LEDs.
- Double-check pin numbers (BCM vs BOARD).
