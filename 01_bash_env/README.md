# Bash script exercise - dev environment setup

Exercise: https://courses.dallard.tech/linux/bash_exo/

## Part 1 - Shell

- Default shell of my user: `echo $0` (running shell) or `dscl . -read /Users/$USER UserShell` on macOS / `getent passwd $USER` on Linux
- Login shell: `echo $SHELL` (e.g. `/bin/zsh` on macOS, `/bin/bash` on most Linux distributions)
- Framework: Oh My Zsh (zsh) or Oh My Bash (bash), then `plugins=(git)` in `~/.zshrc` / `~/.bashrc`
- Git alias check: `gst` = `git status`

**What's the purpose of the `source` command?**
`source file` (or `. file`) runs the file inside the current shell instead of a new one. Changes like variables, aliases and functions stay in the current session, so `source ~/.zshrc` reloads the config without opening a new terminal.

## Part 2 - Python

`python3 --version` (use `python3` explicitly, since `python` can still point to Python 2 on some systems)

## Part 3 - `env_install.sh`

```bash
chmod +x env_install.sh
./env_install.sh            # install / check everything
./env_install.sh --dry-run  # only print the install commands
```

| Feature | How |
|---|---|
| 1. Pretty printing | `pretty_print "msg" [ok|warn|error]`, `printf` with blank lines and ANSI colours |
| 2. OS detection | `$OSTYPE` (`linux-gnu*`, `darwin*`, `msys*`/`cygwin*`) |
| 3. Python check | `command -v python3`, else `apt-get install python3` / `brew install python` |
| 4. pip check | `python3 -m pip --version`, else `apt-get install python3-pip` |
| 5. Jupyter | `apt-get install jupyter-notebook` / `brew install jupyterlab` |
| 6. macOS health | `brew doctor` |
| Bonus | colours, strict mode (`set -euo pipefail`), `--dry-run` flag |

## Part 4 - Checklist

- [ ] Prompt shows the framework theme
- [ ] `gst` works
- [ ] `python3 --version` returns 3.x
- [ ] `python3 -m pip --version` works
- [ ] `jupyter notebook` launches
- [ ] macOS: `brew doctor` has no serious issue
