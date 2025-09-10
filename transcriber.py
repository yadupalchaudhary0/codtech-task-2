import speech_recognition as sr

def transcribe_audio(file_path):
    """
    Transcribes an audio file to text using Google's Web Speech API.
    """
    # Create a recognizer object
    recognizer = sr.Recognizer()
    
    # Open the audio file
    with sr.AudioFile(file_path) as source:
        print("Listening to the audio file...")
        # Record the audio data from the file
        audio_data = recognizer.record(source)
        
        try:
            # Use Google's API to recognize the speech
            text = recognizer.recognize_google(audio_data)
            return text
        except sr.UnknownValueError:
            return "Could not understand the audio. The speech might be unclear."
        except sr.RequestError as e:
            return f"API request failed; {e}"

# --- Main part of the script ---
if __name__ == "__main__":
    # The name of the audio file to be transcribed
    audio_file_name = "sample.wav" 
    
    print(f"Attempting to transcribe '{audio_file_name}'...")
    
    # Get the transcribed text
    transcribed_text = transcribe_audio(audio_file_name)
    
    # Display the result
    print("\n" + "="*50 + "\n")
    print("--- TRANSCRIBED TEXT ---")
    print(transcribed_text)