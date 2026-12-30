# swayshot
As of i do really need something like flameshot to do screenshots,

add markings and hints or blur parts e.t.c

And no it is not working on sway!


So I wrote a stupid little script that saves a rectangular selection as a screenshot

with grim and slurp and then opens it in swappy so that you can add your markers,

the edited screenshot is then saved in swappy's save directory (see below).


![animation](https://raw.githubusercontent.com/killajoe/sway_tools/refs/heads/main/swayshot/images/swayshot.gif)


# How it works

Setting up keybinds in Sway

If you use Sway’s config (usually `$HOME/.config/sway/config`), you can bind keys to run the script:

```
# screenshot

# select region
bindsym $mod+Print exec  --no-startup-id $HOME/.config/sway/scripts/swayshot -s

# of all screens
bindsym --release Print exec --no-startup-id $HOME/.config/sway/scripts/swayshot -a

# 5 seconds delay before selected region will get shot
bindsym $mod+Shift+Print exec  --no-startup-id $HOME/.config/sway/scripts/swayshot -s -d 5

```
---

```
Options from commandline:
-a, --all      Screenshot all screens
-s, --select   Select a region and edit with swappy
-d, --delay X  Delay X seconds before taking the screenshot
```
---

Replace `$HOME/.config/sway/scripts/swayshot*` with the actual path to the script.


# Where are the screenshots saved?

swayshot uses the same directory as swappy, so both tools always save to one place.

The directory is read from swappy's config (`$HOME/.config/swappy/config`, key `save_dir`).

If there is no swappy config (or no `save_dir` in it), swappy's own default is used,
which is the first existing directory of:

```
$XDG_DESKTOP_DIR
$XDG_CONFIG_HOME/Desktop
$HOME/Desktop
$HOME
```

On most sway setups there is no `~/Desktop`, so without a config the screenshots land directly in `$HOME`.

To save them into `~/Pictures/screenshots` use this swappy config
(EndeavourOS ships it with `eos-settings-sway`):

```ini
# $HOME/.config/swappy/config
[Default]
save_dir=${XDG_PICTURES_DIR:-$HOME/Pictures}/screenshots
save_filename_format=screenshot_%Y-%m-%d_%H-%M-%S.png
early_exit=true
```

swayshot sets `XDG_PICTURES_DIR` for swappy, so this also works with localized picture folders (needs `xdg-user-dirs`).
If you start swappy without swayshot and `XDG_PICTURES_DIR` is not set in your session, `~/Pictures/screenshots` is used.
If you prefer a fixed path, use `save_dir=$HOME/Pictures/screenshots` instead.

**Note:** swappy 1.9.0 and newer no longer runs commands in `save_dir`.
If your config still has `save_dir=$(xdg-user-dir PICTURES)/screenshots`, replace it with the line above.
Otherwise swappy ignores it and saves to its default directory (usually `$HOME`),
and swayshot keeps only the unedited screenshot.

The directory gets created if it does not exist.


# Saving in swappy (-s mode)

- Press the **save button** (or `Ctrl+S`) in swappy to save your edited screenshot.
  With `early_exit=true` swappy closes right after saving.
- If you close swappy **without saving**, swayshot keeps the unedited screenshot.
- In both cases the screenshot is copied to the clipboard and a notification shows the path.