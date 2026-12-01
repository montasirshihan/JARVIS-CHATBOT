import speech_recognition as sr
import webbrowser
from gtts import gTTS
from playsound import playsound
import os
import time
import MusicLibrary
from OpenApi import airesponse 

recognizer = sr.Recognizer()



def Speak(text):
    print(f"DEBUG Speak called with: {text}")
    clean_text = text.replace("\n", " ").strip()
    try:
       
        tts = gTTS(text=clean_text, lang='en', slow=False)
        audio_file = "voice.mp3"
        tts.save(audio_file)
        
        # Audio file play kora
        playsound(audio_file)
        
        # Play howar por file ta delete kore dewa jate folder clean thake
        if os.path.exists(audio_file):
            os.remove(audio_file)
    except Exception as e:
        print(f"Speech Error: {e}")


def Processcommand(c):
    print(f"Command received: {c}")
    if "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
        Speak("Opening YouTube")
    elif "open google" in c.lower():
        webbrowser.open("https://google.com")
        Speak("Opening Google")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://www.linkedin.com")
    elif c.lower().startswith("play"):
         song= c.lower().split(" ")[1]
         link=MusicLibrary.music[song]
         webbrowser.open(link)

    else:
         #let open ai handle the rest user request
         aireply= airesponse(c)
         Speak(aireply)

         

if __name__ == "__main__":
    Speak("Initializing Jarvis...")

    #Listen for the wake word "Jarvis"

    while True:

        try:

            # obtain audio from the microphone
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                print("Listening...")
                # Background noise adjust korar jonno
                recognizer.adjust_for_ambient_noise(source, duration=0.8)
                audio = recognizer.listen(source)
            

            # recognize speech using google
                

                    
                print("Recognizing...")
                # Google-er free speech recognition use korchi
                word = recognizer.recognize_google(audio)
                print(f"DEBUG: Google heard -> '{word}'")

                    
                if ("jarvis" in word.lower() or "jervis" in word.lower()):
                        Speak("Yah")
                        time.sleep(0.5)  # <--- Speaker-er awaj thamar jonno choto ekta pause
                        print("Jarvis Active. Waiting for command...")
                        #Listen for command
                        try:
                            with sr.Microphone() as source:
                                    
                                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                                    command = recognizer.recognize_google(audio)

                                    Processcommand(command)

                        except sr.UnknownValueError:
                            print("Sorry, I could not understand the audio.")
                            Speak("Sorry sir, I could not understand.")
                        except sr.RequestError as e:
                            print(f"Could not request results from Google Speech Recognition service; {e}")
                            Speak("Network error.")


        except sr.UnknownValueError:
            # Wake word na bujhle shudhu print korbe, bar bar "Sorry" bolbe na
                print("Could not understand audio, listening again...")
        except sr.RequestError as e:
                print(f"Network error: {e}")
                Speak("Network error.")