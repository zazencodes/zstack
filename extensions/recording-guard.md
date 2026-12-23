# Recording Guard

## What you get

macOS can end a screen recording when your disk is getting full, even with more than 10 GB free. Recording Guard runs in the background and prevents that for QuickTime, the Cmd-Shift-5 recorder and OBS. If macOS still ends a recording, a silent red banner covers every screen until you click it.

## Requirements

macOS 14 or later and the Xcode Command Line Tools.

## Installation

Before installing, know how it works: while you record, it pauses `deleted`, the macOS service that clears disk space, and resumes it afterwards or when less than 1 GB is free. It is a workaround, since macOS has no setting for this. The install script adds the app to `/Applications` and starts it at login. [Recording Guard instructions](https://github.com/zazencodes/zc-apps#recording-guard)

## First task

Ask your agent to preview the banner, then click it to dismiss it.

```text
Show me Recording Guard's test banner.
```

Then record your screen for a few seconds. `~/Library/Logs/recording-guard.log` shows disk cleanup pausing and resuming.

## Updating

Pull the `zc-apps` checkout and run Recording Guard’s install script again while you are not recording.

## Uninstalling

Follow the removal commands in the project’s README. They stop the login agent, which resumes the macOS service, then delete the app.
