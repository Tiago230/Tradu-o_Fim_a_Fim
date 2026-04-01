import pyaudiowpatch as pyaudio
import sounddevice as sd


def list_audio_devices():
    devices = []

    with pyaudio.PyAudio() as p:
        for i in range(p.get_device_count()):
            info = p.get_device_info_by_index(i)
            devices.append(info)

    return devices


def list_loopback_devices():
    result = []

    with pyaudio.PyAudio() as p:
        for dev in p.get_loopback_device_info_generator():
            result.append({
                "index": dev["index"],
                "name": dev["name"],
                "maxInputChannels": dev.get("maxInputChannels"),
                "defaultSampleRate": dev.get("defaultSampleRate"),
            })

    return result


def find_loopback_device_by_name(target_name: str):
    target = target_name.lower().strip()

    with pyaudio.PyAudio() as p:
        for dev in p.get_loopback_device_info_generator():
            dev_name = dev["name"].lower()
            if target in dev_name:
                return dev

    return None


def list_output_playback_devices():
    devices = sd.query_devices()
    result = []

    for idx, dev in enumerate(devices):
        if dev["max_output_channels"] > 0:
            result.append({
                "index": idx,
                "name": dev["name"],
                "max_output_channels": dev["max_output_channels"],
                "default_samplerate": dev["default_samplerate"],
            })

    return result


def find_output_device_by_name(target_name: str):
    target = target_name.lower().strip()
    devices = sd.query_devices()

    for idx, dev in enumerate(devices):
        if dev["max_output_channels"] > 0:
            if target in dev["name"].lower():
                return {
                    "index": idx,
                    "name": dev["name"],
                    "max_output_channels": dev["max_output_channels"],
                    "default_samplerate": dev["default_samplerate"],
                }

    return None