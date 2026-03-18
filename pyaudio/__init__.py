"""
Compatibility shim to let libraries that import `pyaudio` run
on Windows / Python 3.12+ by delegating to `pyaudiowpatch`.

This relies on the `PyAudioWPatch` package being installed in
the active virtual environment.
"""

from pyaudiowpatch import *  # noqa: F401,F403
from pyaudiowpatch import PyAudio  # explicit re-export for type checkers

