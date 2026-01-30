#!/usr/bin/env python3
import argparse
from importlib import import_module

EXAMPLES = {
    'blink': 'src.examples.blink_led',
    'dht': 'src.examples.read_dht22',
}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run demo examples')
    parser.add_argument('example', choices=EXAMPLES.keys())
    parser.add_argument('--pin', type=int, default=None)
    parser.add_argument('--simulate', action='store_true')
    args = parser.parse_args()

    mod = import_module(EXAMPLES[args.example])
    if hasattr(mod, 'main'):
        mod.main(pin=args.pin, simulate=args.simulate)
    else:
        raise SystemExit('Example has no main()')
