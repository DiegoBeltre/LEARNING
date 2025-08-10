from tkinter import *
import requests
from PIL import Image, ImageTk
import io
from datetime import datetime
from zoneinfo import ZoneInfo
from cityerror import cityerror

APIKEY = '6c8bf8ba5e3c66c2a3e91e7fda7b7e1a'

root = Tk()
root.config(pady=10, padx=10)
root.title("Weather Fetching")
root.geometry("500x450")
root.bind('<Return>', lambda event: GETWEATHER())

CURRENT = datetime.now(ZoneInfo("America/Denver"))

def GETLOCATION():

    IPLOCATION = "http://ip-api.com/json/"
    LOCATION = requests.get(IPLOCATION)
    WEBDATA = LOCATION.json()

    CITY = WEBDATA["city"]
    COUNTRY = WEBDATA["country"]
    TIMEZONE = WEBDATA["timezone"]

    return CITY, COUNTRY, TIMEZONE

def GETWEATHERBYLOCATION():
    CITY, _, COUNTRY = GETLOCATION()

    URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={APIKEY}&units=imperial"

    response = requests.get(URL)
    WEBDATA = response.json()

    temp = WEBDATA['main']['temp']
    weather = WEBDATA['weather'][0]['description']
    humidity = WEBDATA['main']['humidity']
    wind = WEBDATA['wind']['speed']
    icon = WEBDATA['weather'][0]['icon']

    result = (f"Weather in {CITY}, {COUNTRY}:"
              f"\n{weather.capitalize()}"
              f"\nTemperature: {temp}°F"
              f"\nHumidity: {humidity}%"
              f"\nWind: {wind} MPH")
    results.config(text=result)

    iconURL = f"http://openweathermap.org/img/wn/{icon}@2x.png"
    iconresp = requests.get(iconURL)
    icondata = iconresp.content
    iconimage = Image.open(io.BytesIO(icondata))
    ICON = ImageTk.PhotoImage(iconimage)

    iconlabel.config(image=ICON)
    iconlabel.image = ICON

    with open("weather Log", "a") as W:
        W.write(f"\n{result}")

def GETWEATHER():
     city = entry.get()
     URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={APIKEY}&units=imperial"

     response = requests.get(URL)
     WEBDATA = response.json()

     temp = WEBDATA['main']['temp']
     weather = WEBDATA['weather'][0]['description']
     humidity = WEBDATA['main']['humidity']
     wind = WEBDATA['wind']['speed']
     icon = WEBDATA['weather'][0]['icon']

     result = (f"Weather in {city}:"
               f"\n{weather.capitalize()}"
               f"\nTemperature: {temp}°F"
               f"\nHumidity: {humidity}%"
               f"\nWind: {wind} MPH")
     results.config(text=result)

     iconURL = f"http://openweathermap.org/img/wn/{icon}@2x.png"
     iconresp = requests.get(iconURL)
     icondata = iconresp.content
     iconimage = Image.open(io.BytesIO(icondata))
     ICON = ImageTk.PhotoImage(iconimage)

     iconlabel.config(image=ICON)
     iconlabel.image = ICON

     with open("weather Log", "a") as W:
         W.write(f"\n{result}")

     UPDATETIME()

def UPDATETIME():
     country = countryentry.get()
     city = entry.get()
     timezone = cityerror.get(city, "America/Denver")
     CURRENTTIME = datetime.now(ZoneInfo(f"{timezone}"))
     timelabel.config(text=CURRENTTIME.strftime("%Y-%m-%d %H:%M:%S"))
     timelabel.after(1000, UPDATETIME)
     with open("weather Log", "a") as W:
         W.write(f"\n{CURRENTTIME}")

def LOCATIONTIME():
    _, _, TIMEZONE = GETLOCATION()
    CURRENTTIME = datetime.now(ZoneInfo(TIMEZONE))
    timelabel.config(text=CURRENTTIME.strftime("%Y-%m-%d %H:%M:%S"))
    timelabel.after(1000, LOCATIONTIME)
    with open("weather Log", "a") as W:
        W.write(f"\n{CURRENTTIME}")

location = Button(text="Get weather by location", command=lambda: [GETWEATHERBYLOCATION(), LOCATIONTIME()])
timelabel = Label(text="")
citylabel = Label(text="Enter City")
entry = Entry()
enterbutton = Button(text="ENTER", command=GETWEATHER)
results = Label(text="")
iconlabel = Label()
countryentry = Entry()
countrylabel = Label(text="Enter Region")

location.grid(row=8, column=0)
citylabel.grid(row=0, column=0)
entry.grid(row=1, column=0)
enterbutton.grid(row=4, column=0)
results.grid(row=1, column=2)
iconlabel.grid(row=2, column=2)
timelabel.grid(row=0, column=2)
countryentry.grid(row=3)
countrylabel.grid(row=2)

root.mainloop()