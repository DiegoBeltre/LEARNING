
import sys
import requests
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout
)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import QTimer
from PIL import Image
from io import BytesIO
from datetime import datetime
from zoneinfo import ZoneInfo
from cityerror import cityerror  # Your timezone mapping dict

APIKEY = '6c8bf8ba5e3c66c2a3e91e7fda7b7e1a'

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Weather Fetching (PyQt6)")
        self.setGeometry(100, 100, 500, 450)

        # Widgets
        self.city_label = QLabel("Enter City:")
        self.city_input = QLineEdit()

        self.region_label = QLabel("Enter Region (optional):")
        self.region_input = QLineEdit()

        self.get_weather_button = QPushButton("Get Weather")
        self.get_location_button = QPushButton("Get Weather by Location")

        self.results_label = QLabel("")
        self.icon_label = QLabel()
        self.time_label = QLabel("")

        # Layout setup
        input_layout = QVBoxLayout()
        input_layout.addWidget(self.city_label)
        input_layout.addWidget(self.city_input)
        input_layout.addWidget(self.region_label)
        input_layout.addWidget(self.region_input)
        input_layout.addWidget(self.get_weather_button)
        input_layout.addWidget(self.get_location_button)

        display_layout = QVBoxLayout()
        display_layout.addWidget(self.results_label)
        display_layout.addWidget(self.icon_label)
        display_layout.addWidget(self.time_label)

        main_layout = QHBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addLayout(display_layout)

        self.setLayout(main_layout)

        # Signals
        self.get_weather_button.clicked.connect(self.get_weather)
        self.get_location_button.clicked.connect(self.get_weather_by_location)

        # Timer for updating time label
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)

        self.current_timezone = ZoneInfo("America/Denver")  # default timezone
        self.current_city = None
        self.current_country = None

    def get_location(self):
        try:
            response = requests.get("http://ip-api.com/json/")
            data = response.json()
            city = data["city"]
            country = data["country"]
            timezone = data["timezone"]
            return city, country, timezone
        except Exception as e:
            self.results_label.setText("Error getting location.")
            return None, None, None

    def fetch_weather(self, city, country):
        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={APIKEY}&units=imperial"
            response = requests.get(url)
            data = response.json()

            temp = data['main']['temp']
            weather = data['weather'][0]['description']
            humidity = data['main']['humidity']
            wind = data['wind']['speed']
            icon_code = data['weather'][0]['icon']

            result_text = (f"Weather in {city}, {country}:\n"
                           f"{weather.capitalize()}\n"
                           f"Temperature: {temp}°F\n"
                           f"Humidity: {humidity}%\n"
                           f"Wind: {wind} MPH")
            self.results_label.setText(result_text)

            # Fetch and show icon
            icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
            icon_response = requests.get(icon_url)
            image = Image.open(BytesIO(icon_response.content))
            image = image.convert("RGBA")
            data = image.tobytes("raw", "RGBA")
            qimage = QPixmap()
            qimage.loadFromData(icon_response.content)
            self.icon_label.setPixmap(qimage)

            # Update current city and country for time updates
            self.current_city = city
            self.current_country = country

            # Update timezone for current city
            tz = cityerror.get(city, "America/Denver")
            self.current_timezone = ZoneInfo(tz)

            # Start timer to update time every second
            if not self.timer.isActive():
                self.timer.start(1000)

            # Log to file
            with open("weather Log", "a") as f:
                f.write(f"\n{result_text}")

        except Exception as e:
            self.results_label.setText("Error fetching weather.")

    def get_weather(self):
        city = self.city_input.text().strip()
        country = self.region_input.text().strip() or "Unknown"
        if city:
            self.fetch_weather(city, country)
        else:
            self.results_label.setText("Please enter a city.")

    def get_weather_by_location(self):
        city, country, timezone = self.get_location()
        if city and country:
            self.fetch_weather(city, country)
            self.current_timezone = ZoneInfo(timezone)

    def update_time(self):
        if self.current_city:
            now = datetime.now(self.current_timezone)
            self.time_label.setText(now.strftime("%Y-%m-%d %H:%M:%S"))
            # Also log time periodically (optional)
            with open("weather Log", "a") as f:
                f.write(f"\n{now}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec())