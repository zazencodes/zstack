# Livestream

## What you get

My OBS setup as a starting point. OBS sends one stream to a small server you run, which passes it to Twitch, YouTube and X. Chat from all three floats on your desktop where viewers can’t see it. Your agent runs the go-live checklist and waits for your approval before anything is public.

It includes the see-through camera effect from my YouTube videos. You can use that part alone, for recordings too, with only OBS.

## Requirements

For the camera effect, OBS and a camera. For streaming, also a Linux server with Docker, a private network such as Tailscale, Google Chrome, Social Stream Ninja, the Xcode Command Line Tools and accounts on the platforms you stream to. X needs a paid plan.

## Installation

Choose the camera effect alone or the full setup. For the full setup, decide which platforms you want and have their stream keys ready. Enter keys and passwords yourself in the `.env` files. Loading the OBS profile adds a separate profile and scene collection. [Livestream instructions](https://github.com/zazencodes/livestream#readme)

## First task

For the camera effect, record a few seconds in OBS and check that you can read the text behind your camera.

For the full setup, ask your agent for a check that starts nothing:

```text
Run the livestream preflight with --check-only and explain anything that fails.
```

Starting the stream in OBS goes live publicly, so never use it as a test.

## Updating

Commit or copy your own OBS changes in `obs/` first, then pull the repository and compare them. Rerun the preflight.

## Uninstalling

Remove the Livestream profile, scene collection and chat plugin from OBS, then stop the relay on the server. Ask the owner before deleting recordings or `.env` files, and suggest resetting the stream keys.
