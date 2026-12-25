# Mavi

**Project under development**

Mavi is a voice assistant written in Python. It listens to what you say and asks Groq. Then Mavi speaks the answer out loud or, if Groq recognizes a command, opens an app or a website, or changes the volume.

## How it works

1. When you run `Mavi.py`, Mavi starts asleep and listens to everything that is said.
2. Mavi wakes up when you say "Mavi" and plays a beep.
3. Your speech is converted to text by Google's speech recognition.
4. The text is sent to Groq, which either gives a text answer (it can search the internet) or runs a command, such as opening apps or websites, or changing the volume.
5. The answer is cleaned and read out loud with a Portuguese (Brazil) Windows voice.

Everything you say is sent to Google, and the question is sent to Groq, so an internet connection is required.

![Mavi workflow diagram](imagens/diagrama.png)

## Setup

1. Install Python 3.13.
2. Install the dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with one variable:
   - `GROQ_API_KEY`: your Groq API key.
4. `prompt.txt` holds the rules sent to Groq, and you can edit it freely.
5. Make sure a Portuguese (Brazil) voice, such as Microsoft Maria, is installed in Windows.

## Run

1. Run `python Mavi.py`.
2. There are two ways to talk to Mavi:
   - Say "Mavi", wait for the beep, and ask.
   - Say "Mavi" and your request in the same sentence.
3. To turn Mavi off, say "Mavi, desligar".

## Planned

1. A wake word system that respects privacy.
2. A history of messages.

## Credits

- `bip.wav`: "UIAlert_Notification lasolisa 4" (ID 2066), from BigSoundBank.com, CC0.