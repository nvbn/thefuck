# Changelog

## Unreleased

### Fixed
- **Python 3.12+ startup crash**: `distutils` was removed from the stdlib in
  3.12, so `thefuck`/`fuck` died with `ModuleNotFoundError` before doing
  anything. `thefuck/system/unix.py` now uses `shutil.which` (with a
  Python 2 `distutils` fallback). Verified on 3.10–3.14.
- **`thefuck --version` crash** on modern environments: `pkg_resources` is
  gone from setuptools >= 84; `get_installation_version()` now handles a
  missing distribution instead of falling into the removed fallback.
- **`apt_invalid_operation` rule never fired on apt 3.0** (Ubuntu 25.04+ /
  Debian 13+): apt changed `E: Invalid operation X` to `Error: Invalid
  operation X`, so the rule missed and the `history` rule's fuzzy match
  suggested unrelated commands from shell history (e.g. `sudo apt install
  samba` for `sudo apt instal cowsay`). The rule now:
  - matches both error prefixes via `Invalid operation (\S+)` regex,
  - parses the operation from the error line instead of the last word of
    the whole output,
  - stops parsing `apt --help` at the first non-command line (footer words
    like `See`/`apt(8)` no longer become suggestion candidates),
  - suggests close matches with the default 0.6 cutoff instead of 0.1
    (no more junk 2nd/3rd suggestions),
  - falls back to a built-in list of known operations if a future apt help
    format breaks parsing.
- **Test suite on modern pytest (8/9)**: removed a mark-on-fixture
  collection error in `tests/shells/conftest.py`; fixed cross-test
  `memoize` pollution of `get_all_executables` (the 4
  `test_utils.py` failures) with the existing `no_memoize` idiom.

### Changed
- **`setup.py`**: no longer imports `pkg_resources` (pip < 6 check removed);
  `fastentrypoints` import is optional — installation works on modern
  setuptools, which removed both `pkg_resources` and `easy_install`.
- **`install.sh`**: replaced the dead "Installation script is deprecated!"
  stub with a working root-free installer: installs this checkout when run
  in the repo, the PyPI release when piped from the web; falls back from
  `--user` to `--break-system-packages` on PEP 668 externally-managed
  Pythons; warns when `~/.local/bin` is not on PATH; prints alias setup
  instructions.
- **CI / tox**: matrix now includes Python 3.12 and 3.13
  (`PYTHON_LATEST=3.13`); actions bumped (checkout@v4, setup-python@v5,
  cache@v4); `python setup.py develop` replaced by `pip install -e .`
  (removed from modern setuptools); tox envlist extended to py312/py313.
- **`git_remote_delete` rule**: `re.sub(..., count=1)` — positional count
  is deprecated on Python 3.13+ and will error in a future version.

### Added
- `tests/system/test_unix.py` — covers `open_command` through the new
  `shutil.which` import.
- 4 new tests for the apt rule: apt 3.0 error format, help-footer
  pollution, unknown-help-format fallback, and the `sudo apt instal cowsay`
  end-to-end case.

### Docs
- `CONTRIBUTING.md`: dev install is `pip install -e .`.
