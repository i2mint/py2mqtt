> built 2026-12-23 21:10 UTC from 8bd8481 (main) · py2mqtt 0.0.2. Details: build_info.json

# index.html.md

# py2mqtt

Interfaces for Python to transmit, receive, and act on data over an MQTT connection.

To install:	`pip install py2mqtt`.
If running from source, you must install `paho-mqtt` and `stream2py`.

You must also have access to an MQTT broker (usually on localhost).

## Installing an MQTT broker on OS X

https://formulae.brew.sh/formula/mosquitto

```bash
$ brew install mosquitto

$ brew services start mosquitto
```

## Audio playback demo

1. Ensure you have `pyaudio` installed. If not: `pip install pyaudio` + some system installs (http://people.csail.mit.edu/hubert/pyaudio/).
2. Run the file `py2mqtt/examples/mqtt_pcm_stream_playback.py`.

```python
from py2mqtt.examples.mqtt_writer import MQTTTopicWriter
from py2mqtt import sample_data_dir_path
import os

# Enter a filename with PCM data (or use this default one)
# For this demo, should be 16-bit, 2 channels, 44100 Hz
src_wav_filepath = os.path.join(sample_data_dir_path, 'drumloop.wav')

topic = 'test_topic'
chk_size = 2048  # you may modify these values
n_chunks = 1000
with open(src_wav_filepath, 'rb') as fp:
    writer = MQTTTopicWriter(topic, fp)
    for i in range(n_chunks):
        writer.push(fp.read(chk_size))
```

You should hear the WAV file played back after being chunked, passed through the MQTT broker as a series of messages, and reassembled by the reader.


# api.html.md

# API reference

| [`py2mqtt`](_autosummary/py2mqtt.html.md#module-py2mqtt)   | Interfaces for Python to transmit, receive, and act on data over an MQTT connection.   |
|---------------------------------------------------------------------------|----------------------------------------------------------------------------------------|


# _autosummary/py2mqtt.html.md

# py2mqtt

Interfaces for Python to transmit, receive, and act on data over an MQTT connection.

### Modules

| [`client`](_autosummary/py2mqtt.client.html.md#module-py2mqtt.client)                             | Defines functions to instantiate and access an MQTT client.        |
|-----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| [`mqtt_function_caller`](_autosummary/py2mqtt.mqtt_function_caller.html.md#module-py2mqtt.mqtt_function_caller) | Placeholder for calling functions over MQTT (not yet implemented). |
| [`mqtt_reader`](_autosummary/py2mqtt.mqtt_reader.html.md#module-py2mqtt.mqtt_reader)                   | Defines the MQTTTopicReader class                                  |
| [`sample_data`](_autosummary/py2mqtt.sample_data.html.md#module-py2mqtt.sample_data)                   |                                                                    |
| [`util`](_autosummary/py2mqtt.util.html.md#module-py2mqtt.util)                                 | Utils                                                              |


# _autosummary/py2mqtt.client.html.md

# py2mqtt.client

Defines functions to instantiate and access an MQTT client.

### Functions

| [`add_subscription`](_autosummary/py2mqtt.client.html.md#py2mqtt.client.add_subscription)(topic, handler)   | Have `handler` called with the payload of each message on `topic`.   |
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


# _autosummary/py2mqtt.mqtt_function_caller.html.md

# py2mqtt.mqtt_function_caller

Placeholder for calling functions over MQTT (not yet implemented).


# _autosummary/py2mqtt.mqtt_reader.html.md

# py2mqtt.mqtt_reader

Defines the MQTTTopicReader class

### Classes

| [`MQTTTopicReader`](_autosummary/py2mqtt.mqtt_reader.html.md#py2mqtt.mqtt_reader.MQTTTopicReader)(topic[, mqtt_config, ...])   | Reads messages from an MQTT topic into an internal buffer and exposes a read() interface.   |
|-----------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|

### *class* py2mqtt.mqtt_reader.MQTTTopicReader(topic, mqtt_config=None, keepalive=False, max_buffer_len=None)

Bases: `SourceReader`

Reads messages from an MQTT topic into an internal buffer and exposes a read() interface.

It receives messages from its creation to its `close()`, and again after `open()`.
With `keepalive`, closing it stops neither the client nor the buffering.

#### close()

Close and clean up source reader.
Will be called when StreamBuffer stops or if an exception is raised during read and append
loop.

#### info()

A dict with important source info. Default can be init_kwargs and open timestamp.

This info will be available in BufferReader after SourceReader has opened but any changes
made between open and close are not guaranteed to be visible. Any continuous status updates
should be included with read data instead.

* **Returns:**
  dict

#### key(data)

Base sorted case: assume first 64 bits of payload are a timestamp.

#### open()

Set up source to be read and set some source info affected by open time like the time of
open. Will be called in StreamBuffer immediately before first read.

#### read()

Read the next item, or `None` if nothing is ready.

#### receive(payload)

Appends an incoming message payload to the read buffer.

If max_buffer_len is set and the read buffer is full, shifts the first value off the buffer.


# _autosummary/py2mqtt.sample_data.html.md

# py2mqtt.sample_data


# _autosummary/py2mqtt.util.html.md

# py2mqtt.util

Utils


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-23 21:10 UTC** from commit 8bd8481 on branch main, for **py2mqtt 0.0.2** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 8bd8481c52f5f229329ca559c039ff22554e1263 |
| Branch              | main                                     |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/py2mqtt        |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/py2mqtt                                                                |
| Run          | 51438682140                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 8bd8481c52f5f229329ca559c039ff22554e1263 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme pydata_sphinx_theme) |
| accent        | #894200                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.2, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/py2mqtt && cd py2mqtt
git checkout 8bd8481c52f5f229329ca559c039ff22554e1263
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


