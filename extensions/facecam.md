# Facecam

## What you get

A plain front-facing camera window. Show or hide it from the menu bar, resize it and place it anywhere on screen while you record.

This is not the see-through camera effect from my YouTube videos. That comes from OBS and is part of [Livestream](livestream.md).

## Requirements

macOS 14 or later, the Xcode Command Line Tools and a camera with a 1080p mode.

## Installation

The install script builds the app, replaces any copy in `/Applications` and launches it. macOS asks for camera access the first time. [Facecam instructions](https://github.com/zazencodes/zc-apps#facecam)

## First task

Click the Facecam icon in the menu bar and drag the window to a corner. Record a few seconds of your screen and check that you appear in the video. Right-click the icon to choose another camera or turn mirroring on or off.

## Updating

Pull the `zc-apps` checkout and run Facecam’s install script again.

## Uninstalling

Quit Facecam and delete it from `/Applications`.
