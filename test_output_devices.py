from audio.devices import list_loopback_devices, list_output_playback_devices

print("\n=== LOOPBACK DEVICES (captura do áudio do sistema) ===\n")
for dev in list_loopback_devices():
    print(f'[LOOPBACK] index={dev["index"]} | name={dev["name"]}')

print("\n=== OUTPUT DEVICES (saída para tocar TTS) ===\n")
for dev in list_output_playback_devices():
    print(f'[OUTPUT] index={dev["index"]} | name={dev["name"]}')