# py2mqtt.client

Defines functions to instantiate and access an MQTT client.

### Functions

| [`add_subscription`](#py2mqtt.client.add_subscription)(topic, handler)   | Have `handler` called with the payload of each message on `topic`.   |
|-------------------------------------------------------------------------------------|----------------------------------------------------------------------|
| `get_client`()                                                                      |                                                                      |
| `get_subscriptions`()                                                               |                                                                      |
| `init_client`([hostname, port, timeout, ...])                                       |                                                                      |
| `mqtt_listen`()                                                                     |                                                                      |
| `mqtt_listening`()                                                                  |                                                                      |
| `mqtt_stop_listening`()                                                             |                                                                      |
| `on_connect`(client, userdata, flags, rc)                                           |                                                                      |
| `on_message`(client, userdata, msg)                                                 |                                                                      |
| `publish`(topic, payload)                                                           |                                                                      |

### py2mqtt.client.add_subscription(topic, handler)

Have `handler` called with the payload of each message on `topic`.

A topic may have several handlers, or none: `None` adds none, and to silence a topic
write `subscriptions[topic] = None`. A new topic that is added after the client
connected is subscribed to at once.
