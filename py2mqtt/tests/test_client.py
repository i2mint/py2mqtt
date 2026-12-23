"""Tests of the client's subscriptions and of the topic reader, without a broker."""

import importlib
import sys
from types import SimpleNamespace

import pytest

import py2mqtt
from py2mqtt import client as client_module
from py2mqtt.mqtt_reader import MQTTTopicReader


class _Client:
    """Stands for a paho client."""

    def __init__(self, connected):
        self.connected = connected
        self.topics = []

    def is_connected(self):
        return self.connected

    def subscribe(self, topic):
        self.topics.append(topic)

    def loop_stop(self):
        pass


@pytest.fixture(autouse=True)
def no_subscriptions(monkeypatch):
    monkeypatch.setattr(client_module, "subscriptions", {})
    monkeypatch.setattr(client_module, "client_dict", {})


def _receive(topic, payload):
    message = SimpleNamespace(topic=topic, payload=payload)
    client_module.on_message(None, None, message)


def test_import_needs_no_backport(monkeypatch):
    monkeypatch.setitem(sys.modules, "importlib_resources", None)  # cannot be imported
    importlib.reload(py2mqtt)
    assert (py2mqtt.sample_data_dir_path / "drumloop.wav").is_file()
    assert (py2mqtt.sample_data_dir / "drumloop.wav").is_file()


def test_a_topic_may_have_several_handlers():
    first, second = [], []
    client_module.add_subscription("topic", first.append)
    client_module.add_subscription("topic", second.append)
    client_module.add_subscription("other", second.append)
    _receive("topic", b"1")
    _receive("other", b"2")
    _receive("unknown", b"3")
    assert (first, second) == ([b"1"], [b"1", b"2"])
    assert list(client_module.get_subscriptions()) == ["topic", "other"]


def test_a_handler_added_twice_is_called_once():
    received = []
    handler = received.append
    client_module.add_subscription("topic", handler)
    client_module.add_subscription("topic", handler)
    _receive("topic", b"1")
    assert received == [b"1"]


@pytest.mark.parametrize("connected, subscribed", [(True, ["late"]), (False, [])])
def test_a_topic_added_after_the_connection_is_subscribed_to(connected, subscribed):
    client = client_module.client_dict["client"] = _Client(connected)
    client_module.add_subscription("late", print)
    assert client.topics == subscribed
    client.topics.clear()
    client_module.on_connect(client, None, None, 0)
    assert client.topics == ["late"]


def test_each_reader_keeps_the_messages_of_its_own_topic():
    a, b, limited = (
        MQTTTopicReader("a"),
        MQTTTopicReader("b"),
        MQTTTopicReader("a", max_buffer_len=1.0),
    )
    for topic, payload in [("a", b"1"), ("b", b"2"), ("a", b"3")]:
        _receive(topic, payload)
    assert [a.read(), a.read(), a.read()] == [b"1", b"3", None]
    assert [b.read(), b.read()] == [b"2", None]
    assert [limited.read(), limited.read()] == [b"3", None]
    assert a.info() == {"topic": "a"}


def test_a_handler_written_directly_is_kept():
    direct, added = [], []
    client_module.subscriptions["topic"] = direct.append
    client_module.add_subscription("topic", added.append)
    _receive("topic", b"1")
    assert direct == added == [b"1"]


def test_a_topic_may_have_no_handler():
    client_module.add_subscription("topic", None)
    _receive("topic", b"1")
    assert list(client_module.get_subscriptions()) == ["topic"]


def test_a_handler_that_raises_does_not_stop_the_others():
    received = []
    client_module.add_subscription("topic", int)  # int(b"x") raises
    client_module.add_subscription("topic", received.append)
    with pytest.raises(ValueError):
        _receive("topic", b"x")
    assert received == [b"x"]


def test_a_topic_is_subscribed_to_once():
    client = client_module.client_dict["client"] = _Client(connected=True)
    client_module.add_subscription("topic", print)
    client_module.add_subscription("topic", repr)
    assert client.topics == ["topic"]


@pytest.mark.parametrize("keepalive, kept", [(False, None), (True, b"2")])
def test_a_closed_reader_receives_nothing_more(keepalive, kept):
    client_module.client_dict.update(client=_Client(connected=True), listening=True)
    reader = MQTTTopicReader("topic", keepalive=keepalive)
    # The last message comes in while the client stops
    client_module.client_dict["client"].loop_stop = lambda: _receive("topic", b"1")
    if keepalive:
        _receive("topic", b"1")
    reader.close()
    _receive("topic", b"2")
    assert [reader.read(), reader.read()] == [b"1", kept]
    client_module.client_dict["listening"] = True
    reader.open()
    _receive("topic", b"3")
    assert reader.read() == b"3"


def test_the_reader_of_the_examples_is_the_same():
    from py2mqtt.examples import mqtt_reader

    assert mqtt_reader.MQTTTopicReader is MQTTTopicReader
