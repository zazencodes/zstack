# Changelog

All notable changes to zstack are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Linked Alex’s dotfiles in the README as a reference for his terminal and editor setup.

- Added [aicmd](extensions/aicmd.md) as an optional extension for turning plain English into shell commands.
- Added a Video recording group with [Record Mode](extensions/record-mode.md), [Facecam](extensions/facecam.md) and [Recording Guard](extensions/recording-guard.md).
- Added [Livestream](extensions/livestream.md), an OBS setup for streaming to Twitch, YouTube and X at once.
- Added [Neovim Notebooks](extensions/neovim-notebooks.md) for editing and running Jupyter notebooks in the terminal.
- Added the [`spec-writing`](https://github.com/zazencodes/skills/tree/main/skills/spec-writing) skill for keeping specs in the repo during a build and moving them to the pull request.
- Added the [`job-interview-prep`](https://github.com/zazencodes/skills/tree/main/skills/job-interview-prep) skill for assessing a job opening, preparing for interviews, practicing and debriefing.

### Changed

- Updated the [Record Mode](extensions/record-mode.md) guide to show how to start apps alongside your recording display mode and pages.
- aicommit now exits with an error and lists the files if anything in the working tree changes during a run.
- The [Swipe List](extensions/swipe-list.md) guide covers anonymous fetching with agent-browser, browsing by colour, full page captures and starting the worker as soon as you save something on your Mac.
- The README and setup menu group Agent Plane, Snippets, aicmd, aicommit and Neovim Notebooks under Developer tools.
- Renamed the `gemini-web-research` skill to [`gemini-research-swarm`](https://github.com/zazencodes/skills/tree/main/skills/gemini-research-swarm). It now runs as an Antigravity swarm in tmux and needs the Antigravity CLI and Agent Plane.

## [0.3.0] - 2026-12-01

### Added

- Added [aicommit](extensions/aicommit.md) as an optional extension for committing and pushing changes with Codex and reviewing the resulting diffs.

### Changed

- Each extension in the README now links to its own repository.
- The README shows how the tools work together as an image, drawn with `diagram-viz`.
- The setup skill moved from `skills/zstack` to `.agents/skills/zstack`, with `.claude/skills` linking to it, so Codex and Claude Code load it inside the zstack checkout. If you installed an earlier version, your `zstack` skill links break after updating; paste the install prompt again to relink them.

## [0.2.0] - 2026-11-26

### Added

- Added the [`diagram-viz`](https://github.com/zazencodes/skills/tree/main/skills/diagram-viz) skill to the catalog. It draws architecture diagrams, how-it-works pictures and timelines as images in the ZazenCodes style, and needs macOS, Google Chrome and the Inter and JetBrainsMono Nerd Font fonts.
- Added the [Motion Studio](extensions/motion-studio.md) extension. Your coding agent makes 3D system films and narrated explainers as code, reviews its own frames and audio, and hands you a finished 1920x1080 mp4. It needs macOS, Homebrew, Node.js 22 or later and uv.

## [0.1.0] - 2026-11-24

### Added

- Added the paste-in setup prompt. Your agent clones zstack to `~/.zstack/zstack` and links the `zstack` setup skill into `~/.agents/skills` and `~/.claude/skills`. Setup ends there if you choose no optional parts.
- Added the catalog (`catalog.toml`) of 12 skills from [zazencodes/skills](https://github.com/zazencodes/skills) and five extensions, with what each one needs.
- Added extension guides for Agent Plane, Snippets, Koyomi, precise//en and Swipe List. Each covers requirements, installation, a first task, updating and uninstalling.
- Added **configure zstack**, **update zstack** and **zstack status** requests for changing, updating and checking your stack after setup.
- Added the stack file, `zstack.toml`, which records your installed parts in your private skills repository.
- Added a diagram of how the extensions work together.
