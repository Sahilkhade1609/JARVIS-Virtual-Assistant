import speech_recognition as sr 
import webbrowser
import pyttsx3
import music_lib   #for url of music
import requests
from ai import AI   #build by me to use api of google gemini
recognizer = sr.Recognizer()

newsapiKey=""

def say(text):
    ttsx=pyttsx3.init()
    print("Jarvis:", text)
    ttsx.say(text)
    ttsx.runAndWait()
    ttsx.stop()

def action(c):
    print(f"you said : {c}")
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "play" in c.lower():
        words = c.lower().split()

        i = words.index("play")

        if i + 1 < len(words):
            m = words[i + 1]
            try:
                webbrowser.open(music_lib.music[m])
            except KeyError:
                say("Sorry, this is not available.")
    elif "news" in c.lower():
        response = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapiKey}") #newsapi key

        if response.status_code == 200:
            data = response.json()
            articles = data.get("articles", [])
            count=0
            if articles:
                for a in articles:
                    if count==3:
                        break
                    title = a.get("title")
                    if title:
                        print(title)
                        say(title)
                        count+=1
            else:
                say("No news articles found.")
        else:
            print("Error:", response.status_code, response.text)
            say("Sorry, I could not fetch the news.")

    else :
        try :
            ans=AI(c)
            print(ans)
            say(ans)
        except:
            print("something not working Try again later")
            say("something not working Try again later")
    


    
if __name__=="__main__":
    say("jarvis is initialize.....")

    #listen until you say jarvis

    while True:
        r=sr.Recognizer()


        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("i am listening ....")
                audio=r.listen(source)
            command=r.recognize_google(audio)
            print(command)
            if("jarvis" in command.lower()):
                say("ya jarvis is active")
                print("say any command")
                with sr.Microphone() as source:
                    audio=r.listen(source)
                    command=r.recognize_google(audio)
                    action(command)
            
        except Exception as e:
            print(f"error : {e} ")