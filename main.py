import speech_recognition as sr
import pyttsx3
import webbrowser 
import requests
from openai import OpenAI
import musicLibrary


recoginizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "d093053d72bc40248998159804e0e67d"

def speak(text):
    engine.say(text)
    engine.runAndWait()

def aiPriocess(command):
    
    client = OpenAI(api_key="API_KEY_HERE",
   )
    completion = client.chat.completions.create(
        model="gpt-5",

        messages=[
            {"role": "system", "content": "You are a virtual assistant named Arc skilled in gerneral tasks and like Alexa, and google cloujd"},
            {"role": "user", "content": command}
        ]
    )

    return completion.choices[0].message.content

def processCommaand(c):
    print(c)
    if "open youtube" in c.lower():
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open google" in c.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open facebook" in c.lower():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")
    
    

    elif c in c.lower():
        webbrowser.open("https://www.google.com/search?q={}".format(c))
        speak("Searching for {}".format(c))

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        speak("Playing {}".format(song))
        link = musicLibrary.music[song]
        webbrowser.open(link)
    
    # elif "news" in c.lower():
    #     speak("Here are today's top headlines")
    #     r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
    #     if r.status_code == 200:
    #         data = r.json()
    #         articles = data.get("articles", [])
            
    #         for article in articles:
    #             speak(article['title'])

    # else:
    #     # let open ai handle it
    #     output = aiPriocess(c)
    #     speak(output)   


    else:
        webbrowser.open(f"https://www.google.com/search?q={c}")
        speak("Searching for {}".format(c))
    
      



if __name__ == "__main__":
    speak("Initiallizing jarvis....")
    

    
    
    while True:
        # Linsten for the wake word "Arc"
        # obtain audio from the microphone
        r = sr.Recognizer()
        
        
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                  print("Listening...")
                  audio = r.listen(source, timeout=2, phrase_time_limit=1)
    
            word = r.recognize_google(audio)
            print(word)

            if word.lower() == "hey jarvis" or word.lower() == "jarvis":
                speak("Yes Boss, I am here.")
                
                # Listen for a command
                with sr.Microphone() as source:
                    print("Jarvis Active....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommaand(command)

        except Exception as e:
            print("Error; {0}".format(e))

            
            
            

            
            
            

            
            
        

    
              
    