# aicmd

## What you get

Describe what you want to do in the shell. aicmd drafts a command for you to review, edit and run.

## Requirements

macOS or Linux on x86-64 or ARM64. Choose one model provider. The default uses an OpenAI API key. You can also use a supported signed-in agent CLI or a local model server. [Provider requirements](https://github.com/zazencodes/aicmd/blob/main/docs/requirements.md)

## Installation

Run the upstream installer and make sure its binary directory (by default `~/.local/bin`) is on your PATH. Configure your chosen provider and check the installed version with `aicmd --version`. [Installation and provider setup](https://github.com/zazencodes/aicmd#install)

## First task

```sh
aicmd print the current working directory
```

Review the suggested command at your prompt. If it reads `pwd`, press Enter to print the directory. On Linux systems that disable terminal input injection, aicmd prints the suggestion for you to copy. [Platform support](https://github.com/zazencodes/aicmd/blob/main/docs/portability.md)

## Updating

Rerun the upstream installer with the same install directory. It installs the latest release and preserves your configuration. Check the result with `aicmd --version`. [Installation instructions](https://github.com/zazencodes/aicmd#install)

## Uninstalling

Remove the installed binary (by default `~/.local/bin/aicmd`). Keep your provider settings for a future install, or remove `aicmd.toml` from your configuration directory (by default `~/.config`).
