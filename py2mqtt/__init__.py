"""
Interfaces for Python to transmit, receive, and act on data over an MQTT connection.
"""

from importlib.resources import files

from py2mqtt.util import sample_data_dir

sample_data_dir_path = files("py2mqtt.sample_data")
