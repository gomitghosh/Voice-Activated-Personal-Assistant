# 🎙️ Voice Activated Personal Assistant (Python)

A simple Voice Activated Personal Assistant built with Python that can perform everyday tasks such as checking weather, reading technology news, telling the current time, opening Google, and setting reminders.

## 🚀 Features

* 🎤 Voice Command Support
* ⌨️ Keyboard Input Support
* 🌦️ Real-Time Weather Updates
* 📰 Latest Technology News Headlines
* ⏰ Current Time Announcement
* 🌐 Open Google in Browser
* 🔔 Reminder System
* 🗣️ Text-to-Speech Responses

---

## 🛠️ Technologies Used

* Python 3
* SpeechRecognition
* Pyttsx3
* Requests
* OpenWeatherMap API
* NewsAPI
* Threading
* WebBrowser

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/voice-activated-assistant.git
cd voice-activated-assistant
```

### 2. Install Dependencies

```bash
pip install pyttsx3 SpeechRecognition requests pyaudio
```

> **Note:** PyAudio installation may require additional setup depending on your operating system.

---

## 🔑 API Setup

### OpenWeatherMap API

1. Create an account at https://openweathermap.org
2. Generate an API key.
3. Replace:

```python
WEATHER_API_KEY = "YOUR_API_KEY"
```

### News API

1. Create an account at https://newsapi.org
2. Generate an API key.
3. Replace:

```python
NEWS_API_KEY = "YOUR_API_KEY"
```

---

## ▶️ Running the Assistant

```bash
python main.py
```

When the assistant starts, you can choose:

```text
1. Voice Input
2. Keyboard Input
```

---

## 📋 Available Commands

### Weather

```text
weather
```

Example:

```text
Enter city: Mumbai
```

---

### News

```text
news
```

Reads the latest technology headlines.

---

### Current Time

```text
time
```

Returns the current system time.

---

### Open Google

```text
open google
```

Launches Google in your default web browser.

---

### Set Reminder

```text
reminder
```

Example:

```text
Minutes: 5
Reminder Message: Drink water
```

---

### Exit Assistant

```text
exit
```

Closes the assistant.

---

## 📂 Project Structure

```text
voice-activated-assistant/
│
├── main.py
├── README.md
└── requirements.txt
```

---

## 🔮 Future Improvements

* AI Chat Integration (Gemini/OpenAI)
* WhatsApp Message Automation
* Email Sending
* Music Controls
* Voice Authentication
* GUI Dashboard
* Smart Home Integration
* Multi-language Support

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Built with Python as a beginner-friendly automation and voice assistant project.
