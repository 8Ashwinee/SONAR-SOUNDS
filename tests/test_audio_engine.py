
import pytest

from sonar_sounds.audio_engine.engine import AudioEngine, EngineState


def test_engine_starts_uninitialized():
    engine = AudioEngine()

    assert engine.state == EngineState.UNINITIALIZED
    assert engine.is_running is False


def test_engine_initializes():
    engine = AudioEngine()

    engine.initialize()

    assert engine.state == EngineState.READY


def test_engine_starts_and_stops():
    engine = AudioEngine()

    engine.initialize()
    engine.start()

    assert engine.state == EngineState.RUNNING
    assert engine.is_running is True

    engine.stop()

    assert engine.state == EngineState.READY
    assert engine.is_running is False


def test_engine_cannot_start_before_initialization():
    engine = AudioEngine()

    with pytest.raises(RuntimeError):
        engine.start()


def test_engine_cannot_initialize_twice():
    engine = AudioEngine()
    engine.initialize()

    with pytest.raises(RuntimeError):
        engine.initialize()


def test_engine_cannot_stop_when_not_running():
    engine = AudioEngine()
    engine.initialize()

    with pytest.raises(RuntimeError):
        engine.stop()
