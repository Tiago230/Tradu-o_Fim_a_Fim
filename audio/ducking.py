from ctypes import POINTER, cast
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


class VolumeDucker:
    def __init__(self):
        self.volume = None
        self.original_level = 1.0

        try:
            device = AudioUtilities.GetSpeakers()
            interface = device.EndpointVolume
            self.volume = cast(interface, POINTER(IAudioEndpointVolume))
            self.original_level = self.volume.GetMasterVolumeLevelScalar()
        except Exception as e:
            print(f"[DUCKING] Ducking desativado: {e}")
            self.volume = None

    def lower(self, level: float = 0.25):
        if self.volume is None:
            return
        try:
            self.original_level = self.volume.GetMasterVolumeLevelScalar()
            self.volume.SetMasterVolumeLevelScalar(level, None)
        except Exception as e:
            print(f"[DUCKING] Falha ao baixar volume: {e}")

    def restore(self):
        if self.volume is None:
            return
        try:
            self.volume.SetMasterVolumeLevelScalar(self.original_level, None)
        except Exception as e:
            print(f"[DUCKING] Falha ao restaurar volume: {e}")