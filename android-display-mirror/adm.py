#!/usr/bin/env python3
"""adm: starts scrcpy automatically when an Android device is connected via adb."""
import subprocess

DEFAULT_SCRCPY_COMMAND = "scrcpy --turn-screen-off --stay-awake"

# Per-device overrides, keyed by adb serial (see `adb devices`)
CUSTOM_DEVICE_COMMANDS = {
    "device1-serial": "scrcpy --turn-screen-off --stay-awake --window-x 10 --window-y 10 --window-width 1400 --window-height 700",
    "device2-serial": "scrcpy --turn-screen-off --stay-awake --window-x 10 --window-y 720 --window-width 1517 --window-height 700",
}

running = {}  # serial -> subprocess.Popen


def online_devices():
    """Return the set of serials currently in state 'device'."""
    lines = subprocess.check_output(["adb", "devices"], text=True).splitlines()[1:]
    serials = set()
    for line in lines:
        parts = line.split()
        if len(parts) == 2 and parts[1] == "device":
            serials.add(parts[0])
    return serials


def sync():
    online = online_devices()

    # Forget devices that are gone (allows restart on replug)
    for serial in list(running):
        if serial not in online:
            del running[serial]

    # Start scrcpy for new devices
    for serial in online - running.keys():
        cmd = CUSTOM_DEVICE_COMMANDS.get(serial, DEFAULT_SCRCPY_COMMAND).split()
        cmd += ["--serial", serial]
        print("Running:", cmd, flush=True)
        running[serial] = subprocess.Popen(cmd)

    print("adm: active devices:", sorted(running), flush=True)


def main():
    with subprocess.Popen(["adb", "track-devices"], stdout=subprocess.PIPE, text=True) as track:
        for _ in track.stdout:  # one event per device-state change
            sync()


if __name__ == "__main__":
    main()