import soundfile as sf
import noisereduce as nr

data, sr = sf.read("sample.wav")
reduced = nr.reduce_noise(y=data, sr=sr)

sf.write("sample_clean.wav", reduced, sr)
print("Noise-reduced file saved as sample_clean.wav")