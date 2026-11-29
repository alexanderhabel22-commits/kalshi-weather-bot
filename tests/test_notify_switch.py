"""Master phone-push switch ([alerts] phone_pushes)."""
import os

from wxbot import notify
from wxbot.util import load_config


class _Http:
    def __init__(self):
        self.posts = []

    def post_json(self, url, payload, headers=None):
        self.posts.append((url, payload))


def test_config_has_pushes_off():
    assert notify.pushes_on(load_config()) is False


def test_muted_send_posts_nothing_but_reports_handled(monkeypatch):
    monkeypatch.setenv("NTFY_TOPIC", "test-topic")
    http = _Http()
    assert notify.send(http, load_config(), "t", "m") is True
    assert http.posts == []
    assert notify.send(http, load_config(), "t", "m", dry_run=True) is False


def test_farm_watch_reads_same_switch(monkeypatch):
    import importlib.util
    p = os.path.join(os.path.dirname(__file__), "..", "research_farm", "farm_watch.py")
    spec = importlib.util.spec_from_file_location("farm_watch", p)
    fw = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fw)
    assert fw.pushes_on() is False
    monkeypatch.setenv("NTFY_TOPIC", "test-topic")
    called = []
    monkeypatch.setattr(fw.urllib.request, "urlopen", lambda *a, **k: called.append(1))
    assert fw.send("t", "m", "https://x") is True
    assert called == []
