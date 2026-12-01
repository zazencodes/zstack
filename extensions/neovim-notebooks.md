# Neovim Notebooks

## What you get

Open a Jupyter notebook in the terminal with `nvb`. Edit a cell with your own Neovim config, run it on a Jupyter kernel and see its output below the cell.

## Requirements

macOS or Linux, Rust with Cargo, Neovim 0.12 or newer and a Jupyter kernel. The first task uses Python with `ipykernel`. If you work inside tmux, use version 3.3 or newer. [Upstream requirements](https://github.com/zazencodes/neovim-notebooks#requirements)

## Installation

Run `cargo install nvb` and check that `nvb --version` works in your shell. [Upstream installation instructions](https://github.com/zazencodes/neovim-notebooks#install)

## First task

In a scratch directory, create and open a Python notebook.

```sh
nvb --create example.ipynb
nvb example.ipynb
```

Press `o` to add a code cell, then `Enter` to edit it. Press `i` and type `6 * 7`. Press `Esc` twice to return to notebook navigation, then `r` to run the cell. Check that `42` appears below it and save with `:wq`. [Notebook controls](https://github.com/zazencodes/neovim-notebooks#use)

## Updating

Rerun `cargo install nvb` to install the latest published version. Check it with `nvb --version`.

## Uninstalling

Run `cargo uninstall nvb`. Your notebooks stay in the directories where you saved them.
