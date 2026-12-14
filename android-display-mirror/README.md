# android-display-mirror - adm

Based on [auto-scrcpy](https://gist.github.com/jdvp/842372c384b0b2130a5f7e01ae43ede0) by JD Porterfield.

Automatically mirror your Android phone screen on your desktop as soon as you plug it in via USB.

It listens to `adb track-devices` (event-driven, no polling) and starts
[scrcpy](https://github.com/Genymobile/scrcpy) for every device that comes online.
Unplug and replug the phone to start a new mirror.

## Requirements

- Python 3
- `adb` (Arch: `android-tools`)
- `scrcpy`
- USB debugging enabled on the phone, and the computer authorized once

`sudo pacman -Syu --needed android-tools scrcpy python`

## Installation

`install -Dm755 adm.py ~/.local/bin/adm`

## Usage

Run `adm` in a terminal, or start it automatically (see below).

## Autostart

### sway / i3

Add to your config:

`exec auto-scrcpy`

(Make sure `~/.local/bin` is in your `$PATH`, or use the full path `exec ~/.local/bin/adm`.)

## Configuration

Edit the top of the script:

- `DEFAULT_SCRCPY_COMMAND`: used for every device without a specific entry
- `CUSTOM_DEVICE_COMMANDS`: per-device commands, e.g. window size and position

Get the serial of your device with `adb devices`.

## License

?