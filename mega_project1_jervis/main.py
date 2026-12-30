import os
import re
import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
from google import genai
from gtts import gTTS
import pygame
from dotenv import load_dotenv

load_dotenv()
recognizer = sr.Recognizer()
clock = pygame.time.Clock()


def clean_text(text):
    text = re.sub(r"[*_`#]+", "", text)
    text = re.sub(r"(?m)^\s*[-•>]\s+", "", text)
    return text.strip()


def speak_old(text):
    print(text)
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def speak(text, print_text=True):
    clean = clean_text(text)
    if not clean:
        return
    if print_text:
        print(clean)

    tts = gTTS(clean)
    tts.save("temp.mp3")

    if not pygame.mixer.get_init():
        pygame.mixer.init()

    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        clock.tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")

def speak_sentences(text):
    clean = clean_text(text)
    if not clean:
        return
    print(clean)
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", clean) if s.strip()]
    for sentence in sentences:
        speak(sentence, print_text=False)

def processCommand(c):
    #print(c)
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://www.linkedin.com/.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        res = requests.get(f"https://newsdata.io/api/2/news?apikey=pub_1072c52d0bcc46b49d703b858a11bd21")
        if res.status_code == 200:
            data = res.json()
            articles = data.get('results',[])

            for article in articles:
                speak(article['title'])
    else:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("Set the GEMINI_API_KEY environment variable.")

        client = genai.Client(api_key=api_key, vertexai=False)
        print('In gemini')
        response = client.interactions.create(
            model="gemini-3.5-flash-lite",
            #model="gemini-helium",
            input=f"You are Jarvis, a voice assistant. Reply briefly in 2-3 plain sentences with no markdown or bullet points.\n\nUser: {c}",
        )
        if not response.output_text:
            raise RuntimeError("Gemini returned no text.")
        speak_sentences(response.output_text)

if __name__ == "__main__":
    speak("Initializing Jarvis....")

    while True:

        r = sr.Recognizer()

        print("Recognising ...")
        try :
            with sr.Microphone() as source:
                print("Listening ...")
                audio = r.listen(source,timeout=2,phrase_time_limit=1)
            word = r.recognize_google(audio)
            #print(word.lower())
            if(word.lower() == 'jarvis'):
                #print("hello")
                speak("Ya")
                with sr.Microphone() as source:
                    print("Jarvis active ...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                processCommand(command)
        except Exception as e:
            print("Error; {0}".format(e))