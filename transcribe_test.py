from faster_whisper import WhisperModel

# Use "tiny" first (fastest), switch to "small" later for better accuracy
model = WhisperModel("tiny", device="cpu", compute_type="int8")

# Transcribe the file you just recorded
audio_path = "sample.wav"
segments, info = model.transcribe(audio_path, language="en")

print(f"Detected language: {info.language}")
print("Transcript:")
for seg in segments:
    print(f"[{seg.start:.2f} -> {seg.end:.2f}] {seg.text}")
