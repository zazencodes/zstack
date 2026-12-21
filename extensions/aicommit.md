# aicommit

## What you get

Run `aicommit` in a Git working tree to ask Codex to stage, commit and push your changes. It runs with sandboxing and approval prompts disabled. You can append instructions to the command. After the run, the terminal shows each new commit and its file statistics. Press Enter on a commit to read its diff. If any working file changed during the run, aicommit lists it and exits with an error.

## Requirements

macOS or Linux, Bash, Git with your author name and email configured, and a signed-in Codex CLI with access to `gpt-6-luna`. The launcher uses `uv` with Python 3.10 or later. Interactive review needs `fzf` and `less`. To push, the repository needs a writable Git remote.

## Installation

From the zstack checkout, link the bundled launcher into `~/.local/bin` and check that your shell finds it. The launcher loads its helper from the same checkout. [Installation instructions](../tools/aicommit/README.md#install)

## First task

In a terminal, create a disposable repository with one file and run the launcher there.

```sh
(
  cd "$(mktemp -d)" &&
  git init -q &&
  echo "First fixture" > example.txt &&
  aicommit "Commit only example.txt locally. Skip the push." &&
  git show --stat -1
)
```

Check that the review shows one new commit containing `example.txt`. Press Esc to close it. The final Git command confirms the commit and file independently.

## Updating

Fast-forward the zstack checkout. The installed link picks up both the launcher and its helper.

## Uninstalling

Remove `~/.local/bin/aicommit` after verifying that it links to this checkout’s `tools/aicommit/aicommit`.
