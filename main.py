import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import ollama

recognizer = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://gooogle.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")  
    elif "open linkdin" in c.lower():
        webbrowser.open("https://linkdin.com") 
    elif c.lower().startswith("play"):
        song=c.lower().split[" "]
        musiclibrary.music[song]
        link=musiclibrary.music[song]
        webbrowser.open(link)


    else:
        # ai request
       word= c.lower()
       response = ollama.chat(
        model="llama3.2",
         messages=[
          {
            "role": "user",
            "content": c.lower()
        }])

    speak(response["message"]["content"])


         

if __name__ == "__main__":
    speak("Initialize Jarvis")

    while True:
        r = sr.Recognizer()

        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio= r.listen(source, timeout=2,phrase_time_limit=1)

            word= r.recognize_google(audio)

            if(word.lower()=="jarvis"):
                speak("ya")
                with sr.Microphone() as source:
                    print("jarvis Active")
                    audio=r.listen(source)
                    command=r.recognize_google(audio)


                    processCommand(command )
                      

        except sr.WaitTimeoutError:
            print("No speech detected. Try again.")

        except sr.UnknownValueError:
            print("Could not understand your audio.")
            print("hello")

        except sr.RequestError as e:
            print(f"Google Speech Recognition error: {e}")
            print("hello")
        except Exception as e:
            print(f"Error: {e}")