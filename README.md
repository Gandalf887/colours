# colours
A small colour palette generator in progress...
colours is a simple algorithm based colour palette generator written in Python

## Run it

Python 3 is needed (tkinter comes with it, so there's nothing to install).

    python gui.py

Press space to generate a new palette.

## How it works

Colours works by randomly selecting a colour and building a colour palette from that selection. It either selects an analogous and a complimentary colour or 4 colours evenly spaced around the colour wheel.

## Files

- `palette.py`: Generates the two types of colour palettes.
- `hex_helper.py`: A helper file built to convert a colour to a hex string.
- `gui.py`: A GUI built using tkinter to visualise the colour palette's being generated.

## Ideas for later

Hex text on the stripes, a database for saved palettes, palettes from a photo.