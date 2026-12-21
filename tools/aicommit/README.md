# aicommit

Run `aicommit` in a Git working tree to have Codex stage, commit and push changes. Append instructions to customize a run, for example `aicommit "Split the code and documentation into separate commits."` Codex runs with approval prompts and sandboxing disabled. If any working file changes during the run, aicommit lists it and exits with an error. Afterward, select a new commit to review its diff.

## Install

From the root of your zstack checkout, with `~/.local/bin` on your shell’s `PATH`, run:

```sh
mkdir -p "$HOME/.local/bin"
ln -s "$(pwd -P)/tools/aicommit/aicommit" "$HOME/.local/bin/aicommit"
command -v aicommit
aicommit --help
```

The command should resolve to `~/.local/bin/aicommit`. If that link already points to this checkout, setup is complete. Keep the checkout in place for updates. See the [extension guide](../../extensions/aicommit.md) for prerequisites and a first commit in a disposable repository.

## Tests

From this directory, run the fixture tests with a simulated Codex CLI.

```sh
python3 -m unittest discover -s tests
```
