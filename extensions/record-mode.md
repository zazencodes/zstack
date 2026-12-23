# Record Mode

## What you get

A menu bar toggle for recording your screen. Turning it on switches your main display to a mode you chose for video and opens the pages you want ready. Turning it off puts the display back.

## Requirements

macOS 14 or later and the Xcode Command Line Tools.

## Installation

Decide which display mode you want to record in and which pages to open. The install script builds the app, replaces any copy in `/Applications` and launches it. Your choices go in `~/.config/record-mode/settings.json`; without that file the toggle changes nothing. [Record Mode instructions](https://github.com/zazencodes/zc-apps#record-mode)

## First task

In System Settings, pick the display mode you want to record in, then choose **Copy Current Display Mode** in the Record Mode menu. Switch your display back and ask your agent:

```text
Set up Record Mode with the display mode on my clipboard and open https://example.com/ when I turn it on.
```

Turn Record Mode on and off, and check that the display changes and comes back.

## Updating

Pull the `zc-apps` checkout and run Record Mode’s install script again. Your settings file stays as it is.

## Uninstalling

Turn Record Mode off, quit it and delete it from `/Applications`. Ask the owner before deleting `~/.config/record-mode`.
