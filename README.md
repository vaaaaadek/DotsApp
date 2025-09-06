# Dot Motion Visualizer

A Python/Pygame app visualizing dots moving along various wave functions with interactive controls.

## Features

- Visualize dots moving on different waveforms: sine, triangle, sawtooth, square, cascades, and custom waves.
- Adjustable parameters: number of dots, zoom, speed, dot radius, and function selection.
- Interactive GUI with buttons to tweak settings in real-time.
- Toggle axis display based on number of dots.
- Smooth animations using Pygame.

## Wave Functions Included

- Sine wave
- Triangle wave
- Sawtooth
- Square wave
- Cascade & Reverse cascade
- Circle sawtooth
- Semicircle wave
- Tooth wave
- Descending oscillation
- Composite test wave

## Usage

Run the main script to start the visualization window:

```bash
python main.py
```

Use the GUI buttons to increase/decrease parameters and switch functions.

## Requirements

- Python 3.x
- Pygame

Install dependencies via:

```bash
pip install pygame
```

## Project Structure

- `app.py` — Core app logic, dot management, and drawing.
- `menu.py` — UI menu and button elements.
- `functions.py` — Definitions of wave functions.
- `main.py` — Main loop and event handling.

## Notes

- Designed for educational and visualization purposes.
- Performance depends on number of dots and system capabilities.

---

Made by Pal.  
Philosophy & math vibes included.
