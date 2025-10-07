import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import os
import smtplib
import requests
import speedtest

# Initialize the voice engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wish_me():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am PyBot, your personal assistant. How can I help you today?")

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        print("Say that again please...")
        return "None"
    return query.lower()

# Optional: send email function
def send_email(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('your_email@gmail.com', 'your_password')  # replace with your email & app password
    server.sendmail('your_email@gmail.com', to, content)
    server.close()

# New Feature: Weather Info
def get_weather(city):
    api_key = 'your_openweathermap_api_key'
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(base_url)
    data = response.json()
    if data['cod'] != '404':
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        speak(f"The temperature in {city} is {temp} degree Celsius with {desc}")
    else:
        speak("City not found.")

# New Feature: Internet Speed
def check_speed():
    st = speedtest.Speedtest()
    download = st.download() / 10**6
    upload = st.upload() / 10**6
    speak(f"Your download speed is {download:.2f} Mbps and upload speed is {upload:.2f} Mbps")

# Main Function
if __name__ == "__main__":
    wish_me()
    while True:
        query = take_command()
        
        if 'wikipedia' in query:
            import wikipedia
            query = query.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            speak(result)
        
        elif 'open youtube' in query:
            webbrowser.open("youtube.com")
        elif 'open google' in query:
            webbrowser.open("google.com")
        elif 'open stackoverflow' in query:
            webbrowser.open("stackoverflow.com")
        elif 'play music' in query:
            music_dir = 'C:\\Users\\YourName\\Music'
            songs = os.listdir(music_dir)
            os.startfile(os.path.join(music_dir, songs[0]))
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")
        elif 'open vscode' in query:
            os.startfile("C:\\Users\\YourName\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")
        elif 'send email' in query:
            try:
                speak("What should I say?")
                content = take_command()
                to = "receiver_email@gmail.com"
                send_email(to, content)
                speak("Email has been sent!")
            except Exception as e:
                speak("Sorry, I am unable to send the email.")
        elif 'weather' in query:
            speak("Which city?")
            city = take_command()
            get_weather(city)
        elif 'internet speed' in query:
            check_speed()
        elif 'exit' in query or 'quit' in query:
            speak("Goodbye!")
            break
