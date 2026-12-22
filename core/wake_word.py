"""
Optional custom wake-word hook for Kiyuju AI.

The original project depended on a pretrained wake phrase tied to the old
assistant branding. This build deliberately does not bundle or reference that
old wake model. The normal microphone/manual wake flow remains available.
"""
from __future__ import annotations
import queue
import threading
from typing import Callable

DEFAULT_THRESHOLD = 0.5
SAMPLE_RATE = 16000
WAKE_MODEL = "custom_kiyuju_wakeword"


def is_installed() -> bool:
    return False


def is_ready() -> bool:
    # A custom trained model can be added later without changing the assistant
    # identity. Until then the feature stays safely disabled.
    return False


def install_and_download(logger: Callable[[str], None] = print) -> tuple[bool, str]:
    logger("Custom wake word is not bundled. Use the normal microphone or Wake Now button.")
    return False, "Custom Kiyuju wake word is not installed."


class WakeWordDetector:
    """No-op detector until a custom Kiyuju wake model is supplied."""

    def __init__(self, on_detect: Callable[[], None],
                 threshold: float = DEFAULT_THRESHOLD,
                 logger: Callable[[str], None] = print):
        self._on_detect = on_detect
        self._threshold = threshold
        self._logger = logger
        self._queue: queue.Queue = queue.Queue(maxsize=1)
        self._thread = None
        self._running = False
        self._ready = False

    def start(self) -> bool:
        self._logger("Custom Kiyuju wake word is not installed.")
        return False

    def stop(self) -> None:
        self._running = False
        self._ready = False

    @property
    def ready(self) -> bool:
        return self._ready

    def feed(self, frame_int16) -> None:
        return

    def _loop(self) -> None:
        return
