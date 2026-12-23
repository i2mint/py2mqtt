"""Defines functions to instantiate and access an MQTT client."""

from collections.abc import Callable

import paho.mqtt.client as mqtt

client_dict = {}
subscriptions = {}


class _Handlers(list):
    """The handlers of one topic, called together as one."""

    def __call__(self, payload):
        """Call every handler, also when one of them raises; then raise its error."""
        error = None
        for handler in list(self):
            try:
                handler(payload)
            except Exception as e:
                error = e if error is None else error
        if error is not None:
            raise error


def add_subscription(topic: str, handler: Callable):
    """Have ``handler`` called with the payload of each message on ``topic``.

    A topic may have several handlers, or none: ``None`` adds none, and to silence a topic
    write ``subscriptions[topic] = None``. A new topic that is added after the client
    connected is subscribed to at once.
    """
    is_new = not isinstance(subscriptions.get(topic), _Handlers)
    handlers = subscriptions.setdefault(topic, _Handlers())
    if not isinstance(handlers, _Handlers):  # a handler written there directly
        handlers = subscriptions[topic] = _Handlers([handlers] if handlers else [])
    if handler is not None and handler not in handlers:
        handlers.append(handler)
    client = get_client()
    if is_new and client and client.is_connected():
        client.subscribe(topic)


def _remove_handler(topic: str, handler: Callable):
    """Stop calling ``handler`` for ``topic``, which stays subscribed to."""
    handlers = subscriptions.get(topic)
    if isinstance(handlers, _Handlers) and handler in handlers:
        handlers.remove(handler)


def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {str(rc)}")
    for topic in list(subscriptions):
        client.subscribe(topic)


def on_message(client, userdata, msg):
    handler = subscriptions.get(msg.topic)
    if handler:
        handler(msg.payload)


def init_client(
    hostname="localhost", port=1883, timeout=60, blocking=False, listen=True
):
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    if blocking:
        client.connect(hostname, port, timeout)
    else:
        client.connect_async(hostname, port, timeout)
    client_dict["client"] = client
    client_dict["blocking"] = blocking
    if listen:
        mqtt_listen()
    return client


def get_client():
    return client_dict.get("client")


def mqtt_listening():
    return client_dict.get("listening")


def get_subscriptions():
    return subscriptions.keys()


def mqtt_listen():
    client = client_dict.get("client")
    if client:
        client_dict["listening"] = True
        if client_dict.get("blocking"):
            print("Listening for MQTT messages until process terminates...")
            client.loop_forever()
        else:
            print("Listening for MQTT messages in a separate thread.")
            client.loop_start()
            return client
    return None


def mqtt_stop_listening():
    client = client_dict.get("client")
    if client:
        client_dict["listening"] = False
        client.loop_stop()
    return None


def publish(topic, payload):
    client = client_dict.get("client")
    client.publish(topic, payload)
