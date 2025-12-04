import pyttsx3

def text_to_speech(text, output_file="output.mp3"):
    engine = pyttsx3.init()

    # Choose a voice (optional)
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)  # 0 = male, 1 = female (on Windows)

    engine.save_to_file(text, output_file)
    engine.runAndWait()

    print("Audio saved as", output_file)
