import sounddevice as sd, soundfile as sf
sr = 16000
secs = 5
print("Recording...")
a = sd.rec(int(secs * sr), samplerate=sr, channels=1, dtype='float32')
sd.wait()
sf.write("sample.wav", a, sr)
print("Saved as sample.wav")