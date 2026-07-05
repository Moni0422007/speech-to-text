import sounddevice as sd
import soundfile as sf
import speech_recognition as sr

duration = 5          # Record for 5 seconds
sample_rate = 44100

print("Speak now...")

# Record audio
recording = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="int16"
)

sd.wait()

print("Recording finished.")

# Save recording
sf.write("recording.wav", recording, sample_rate)

# Speech Recognition
recognizer = sr.Recognizer()

with sr.AudioFile("recording.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio)

    print("\nTranscription:")
    print(text)

    with open("transcript.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print("\nTranscript saved successfully!")

except sr.UnknownValueError:
    print("Could not understand the audio.")

except sr.RequestError as e:
    print("Error:", e)