import os
import shutil
import tempfile

import pytest

# Point the bot's data/cache dirs at a temp folder BEFORE wxbot is imported.
_TMP = tempfile.mkdtemp(prefix="wxbot-test-")
os.environ["WXBOT_DATA_DIR"] = os.path.join(_TMP, "data")
os.environ["WXBOT_CACHE_DIR"] = os.path.join(_TMP, "cache")
os.environ.pop("NTFY_TOPIC", None)
os.environ.pop("BANKROLL", None)


@pytest.fixture(autouse=True)
def clean_dirs():
    for d in (os.environ["WXBOT_DATA_DIR"], os.environ["WXBOT_CACHE_DIR"]):
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d, exist_ok=True)
    yield


@pytest.fixture(autouse=True)
def no_aicost_network(monkeypatch):
    from wxbot import aicost
    monkeypatch.setattr(aicost, "_get", lambda path: None)   # reports never hit GitHub in tests


@pytest.fixture(autouse=True)
def no_swing_pause(request, monkeypatch):
    """The $500 swing ([swing] in config.toml) puts other strategies on paper while it runs;
    trader tests check normal live behaviour, so they run as if no swing were active."""
    if request.module.__name__.endswith("test_swing"):
        yield
        return
    from wxbot import swing
    monkeypatch.setattr(swing, "pause_others", lambda cfg, now: False)
    yield


@pytest.fixture(autouse=True)
def pushes_switch_on(request, monkeypatch):
    """config.toml has phone pushes OFF since Nov 28, 2026; the push-logic tests check
    behaviour with pushes on. test_notify_switch checks the off switch itself."""
    if request.module.__name__.endswith("test_notify_switch"):
        yield
        return
    from wxbot import notify
    monkeypatch.setattr(notify, "pushes_on", lambda cfg: True)
    yield
