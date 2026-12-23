#!/bin/sh
# Installs The Fuck without root:
# - from this source checkout when run inside the repository;
# - the latest release from PyPI otherwise (e.g. when piped to sh from the web).

set -u

script_dir=$(CDPATH= cd "$(dirname "$0")" && pwd)

fail() {
    echo "$1" >&2
    exit 1
}

python=
for candidate in python3 python; do
    if command -v "$candidate" >/dev/null 2>&1; then
        python=$candidate
        break
    fi
done
[ -n "$python" ] || fail "No Python found. Install Python 3 first: https://www.python.org/downloads/"

"$python" -m pip --version >/dev/null 2>&1 || \
    fail "pip is missing for $python. Install python3-pip with your OS package manager, or use pipx: https://pipx.pypa.io"

if [ -f "$script_dir/setup.py" ] && [ -d "$script_dir/thefuck" ]; then
    echo "Installing The Fuck from $script_dir"
    target=$script_dir
else
    echo "Installing the latest The Fuck release from PyPI"
    target=thefuck
fi

pip_install() {
    if [ -n "${VIRTUAL_ENV:-}" ] && "$python" -m pip install "$@"; then
        return 0
    fi
    if "$python" -m pip install --user "$@"; then
        return 0
    fi
    echo "Retrying with --break-system-packages for externally managed environments" >&2
    if "$python" -m pip install --user --break-system-packages "$@"; then
        return 0
    fi
    "$python" -m pip install --break-system-packages "$@"
}

if [ "$target" = thefuck ]; then
    pip_install --upgrade thefuck || fail "Installation failed.

Alternatives:
    pipx install thefuck
    brew install thefuck
    sudo apt install thefuck
See https://github.com/nvbn/thefuck#installation for all options."
else
    pip_install "$target" || fail "Installation failed.

Alternatives:
    pipx install .
    pip install -e .
See https://github.com/nvbn/thefuck#installation for all options."
fi

if [ -z "${VIRTUAL_ENV:-}" ] && ! command -v thefuck >/dev/null 2>&1; then
    user_bin=$("$python" -m site --user-base 2>/dev/null)/bin
    echo
    echo "Installed to $user_bin, which is not in your PATH."
    echo "Add this to your shell profile and open a new shell:"
    echo "    export PATH=\"$user_bin:\$PATH\""
fi

echo
echo "To enable the 'fuck' alias, add this to your shell profile (~/.bashrc, ~/.zshrc):"
echo
echo '    eval "$(thefuck --alias)"'
echo
echo "Fish, PowerShell and tcsh users: https://github.com/nvbn/thefuck#manual-installation"
echo "Then open a new shell, run a failing command and type 'fuck'."
