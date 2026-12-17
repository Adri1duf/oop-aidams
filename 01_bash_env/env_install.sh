#!/usr/bin/env bash
# env_install.sh - sets up a basic Python dev environment (python3, pip, Jupyter)
# Usage: ./env_install.sh [--dry-run]
#   --dry-run  show the commands without running them

# Strict mode: stop on errors, unset variables and failed pipes
set -euo pipefail

DRY_RUN=false
if [[ "${1:-}" == "--dry-run" ]]; then
    DRY_RUN=true
fi

# ---------- functions ----------

# Feature 1: pretty printing (blank line before and after, colour by level)
pretty_print() {
    local message="$1"
    local level="${2:-info}"
    local colour="\033[0m"
    case "$level" in
        ok)    colour="\033[0;32m" ;;  # green
        warn)  colour="\033[0;33m" ;;  # yellow
        error) colour="\033[0;31m" ;;  # red
    esac
    printf "\n${colour}%s\033[0m\n\n" "$message"
}

# Runs a command, or only prints it in dry-run mode
run() {
    if [[ "$DRY_RUN" == true ]]; then
        printf "[dry-run] %s\n" "$*"
    else
        "$@"
    fi
}

# Feature 2: OS detection with OSTYPE
detect_os() {
    case "$OSTYPE" in
        linux-gnu*) echo "linux" ;;
        darwin*)    echo "macos" ;;
        msys*|cygwin*) echo "windows" ;;
        *)          echo "unknown" ;;
    esac
}

# Installs a package with the right package manager for the OS
install_package() {
    local linux_pkg="$1"
    local mac_pkg="$2"
    if [[ "$OS" == "linux" ]]; then
        run sudo apt-get update -y
        run sudo apt-get install -y "$linux_pkg"
    elif [[ "$OS" == "macos" ]]; then
        run brew install "$mac_pkg"
    else
        pretty_print "No supported package manager for $OS, install $linux_pkg by hand" error
        exit 1
    fi
}

# ---------- main ----------

OS="$(detect_os)"
pretty_print "Detected OS: $OS (OSTYPE=$OSTYPE)"

if [[ "$OS" == "macos" ]] && ! command -v brew > /dev/null 2>&1; then
    pretty_print "Homebrew is missing, install it first: https://brew.sh" error
    exit 1
fi

# Feature 3: python3 check
if command -v python3 > /dev/null 2>&1; then
    pretty_print "python3 already installed: $(python3 --version)" ok
else
    pretty_print "python3 not found, installing it..." warn
    install_package python3 python
fi

# Feature 4: pip check
if python3 -m pip --version > /dev/null 2>&1; then
    pretty_print "pip available: $(python3 -m pip --version)" ok
else
    pretty_print "pip not found, installing it..." warn
    install_package python3-pip python
fi

# Feature 5: Jupyter Notebook
if command -v jupyter > /dev/null 2>&1; then
    pretty_print "Jupyter already installed: $(command -v jupyter)" ok
else
    pretty_print "Installing Jupyter Notebook..." warn
    install_package jupyter-notebook jupyterlab
fi

# Feature 6: macOS health check
if [[ "$OS" == "macos" ]]; then
    pretty_print "Running brew doctor..."
    # brew doctor returns 1 on simple warnings, so it should not stop the script
    run brew doctor || pretty_print "brew doctor reported warnings, read them above" warn
fi

pretty_print "Done. Try: python3 --version, python3 -m pip --version, jupyter notebook" ok
