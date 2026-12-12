
from enum import Enum


class EngineState(Enum):
    UNINITIALIZED = "uninitialized"
    READY = "ready"
    RUNNING = "running"


class AudioEngine:
    """Manage the lifecycle of the SONAR SOUNDS audio engine."""

    def __init__(self):
        self._state = EngineState.UNINITIALIZED

    @property
    def state(self):
        return self._state

    @property
    def is_running(self):
        return self._state == EngineState.RUNNING

    def initialize(self):
        """Prepare the engine for operation."""
        if self._state != EngineState.UNINITIALIZED:
            raise RuntimeError("Audio engine is already initialized.")

        self._state = EngineState.READY

    def start(self):
        """Start the engine."""
        if self._state != EngineState.READY:
            raise RuntimeError("Audio engine must be initialized before starting.")

        self._state = EngineState.RUNNING

    def stop(self):
        """Stop the engine and return it to the ready state."""
        if self._state != EngineState.RUNNING:
            raise RuntimeError("Audio engine is not running.")

        self._state = EngineState.READY
