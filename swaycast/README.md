# Sway screencast helper (swaycast):

Select a rectangle on your screen, and swaycast records it. With sound if you want.

Pause it, stop it or throw it away, from the tray icon, with a shortcut or from the terminal.

![Demo](images/swaycast-demo.webp)


# Installation

**1. Install the needed packages**

```
sudo pacman -Syu --needed wf-recorder slurp xdg-user-dirs libnotify libpulse
```

Optional, for the tray icon:

```
sudo pacman -Syu --needed python-gobject libayatana-appindicator
```

**2. Get the scripts**

```
mkdir -p ~/.config/sway/scripts
cd ~/.config/sway/scripts
curl -fLO https://raw.githubusercontent.com/killajoe/sway_tools/main/swaycast/swaycast
curl -fLO https://raw.githubusercontent.com/killajoe/sway_tools/main/swaycast/swaycast-tray
chmod +x swaycast
```

Both files have to be in the same folder. No tray icon wanted? Then skip `swaycast-tray`, the rest works without it.

**3. Add the keybinds**

Put this into your Sway config (usually `$HOME/.config/sway/config`):

```
# Screencast keybindings

# Start recording (select area, no audio)
bindsym --release $mod+Shift+y exec $HOME/.config/sway/scripts/swaycast

# Start recording (select area, with audio)
bindsym --release $mod+Shift+a exec $HOME/.config/sway/scripts/swaycast audio

# Stop active recording and save it
bindsym --release $mod+Shift+x exec $HOME/.config/sway/scripts/swaycast stop
```

Pause and abort can have a shortcut too, replace `<key>` with one that is still free in your config:

```
# Pause recording, press again to resume
bindsym --release $mod+Shift+<key> exec $HOME/.config/sway/scripts/swaycast pause

# Abort recording and delete it
bindsym --release $mod+Shift+<key> exec $HOME/.config/sway/scripts/swaycast abort
```

If the scripts are in another folder, change the path. Then reload Sway with `swaymsg reload`.


# How to use it

1. Press `$mod+Shift+y`, or `$mod+Shift+a` if you want sound.
2. The cursor turns into a cross, draw a rectangle around what you want to record. `Esc` cancels.
3. A notification tells you that the recording is running, and the tray icon shows up.
4. Do your thing.
5. Press `$mod+Shift+x`, or click the tray icon and choose **Stop and save**.

The video is saved as `screencast_<date>_<time>.mp4` in the folder `screencasts` inside your videos directory,
usually `~/Videos/screencasts`. The last notification shows the full path.


# Tray icon

Click the icon to open the menu:

| Entry | What it does |
|---|---|
| **Pause** / **Resume** | Pauses the recording and continues it later, you still get one single video |
| **Stop and save** | Ends the recording and saves it |
| **Abort and discard** | Ends the recording and deletes it. Right away, nobody asks you twice! |

The icon is only there while a recording is running or paused. Your bar needs a tray, in Waybar this is the `tray` module.


# Commands

```
swaycast                 Record selected area without audio
swaycast audio           Record with audio, source is detected automatically
swaycast audio mic       Record with microphone only
swaycast audio desktop   Record with desktop sound only
swaycast pause           Pause recording, use it again to resume
swaycast stop            Stop recording and save it
swaycast abort           Stop recording and delete it
swaycast help            Show the help
```

`swaycast audio` mixes microphone and desktop sound if both exist. If there is only one, it takes that one.
And if there is nothing at all, you get a silent movie.

Use headphones when you record microphone and desktop sound together, otherwise you get an echo.


# If something does not work

- **No tray icon:** check that `swaycast-tray` is in the same folder as `swaycast`, that both optional packages
  are installed, and that your bar has a tray.
- **Nothing happens on the shortcut:** check that the script is executable (`chmod +x swaycast`) and that the path
  in your Sway config is right.
- **"Screencast already running":** there is still a recording active, maybe a paused one. End it with `swaycast stop`.
- **Anything else:** the log knows more, see `/tmp/swaycast.log`.