# Record Mode

## What you get

A menu bar toggle for recording your screen. Turning it on switches your main display to a mode you chose for video and opens the apps and pages you want ready. Turning it off restores the display and leaves the apps open.

## Requirements

macOS 14 or later and the Xcode Command Line Tools.

## Installation

Choose a display mode, apps or pages for your setup. The install script builds the app, replaces any copy in `/Applications` and launches it. Put your choices in `~/.config/record-mode/settings.json`. Each setting is optional. The `apps` list takes bundle identifiers for installed apps. [Record Mode instructions](https://github.com/zazencodes/zc-apps#record-mode)

## First task

In System Settings, pick the display mode you want to record in, then choose **Copy Current Display Mode** in the Record Mode menu. Switch your display back and ask your agent:

```text
Set up Record Mode with the display mode on my clipboard. Open QuickTime Player and https://example.com/ when I turn it on.
```

Turn Record Mode on and check that the display changes, QuickTime Player is running and the page opens. Turn it off and check that the display returns to its previous mode.

## Updating

Pull the `zc-apps` checkout and run Record Mode’s install script again. Your settings file stays as it is.

## Uninstalling

Turn Record Mode off, quit it and delete it from `/Applications`. Ask the owner before deleting `~/.config/record-mode`.
