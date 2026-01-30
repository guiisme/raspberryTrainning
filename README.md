# raspberryTrainning

Minimal Raspberry Pi training project with Python examples using `gpiozero` and CircuitPython DHT support.

Quick start

- Create a virtualenv and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

- Run the blink example (simulation available):

```bash
python scripts/run_demo.py blink --pin 17 --simulate
```

- Run the DHT22 example (simulate if not on Pi):

```bash
python scripts/run_demo.py dht --pin 4 --simulate
```

See `docs/SETUP.md` for hardware setup and safety notes.
