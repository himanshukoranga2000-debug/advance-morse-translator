<div align="center">

<img src="assets/banner.svg" alt="Smart Morse Code Translator" width="100%">

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-0f172a?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge)
![TTS](https://img.shields.io/badge/Voice-pyttsx3-22c55e?style=for-the-badge)

**A dark-themed desktop app that turns text into Morse code and back, with sound, speech and a blinking signal light.**

[Demo](#-see-it-in-action) • [Features](#-features) • [Quick Start](#-quick-start) • [How to Use](#-how-to-use) • [Morse Chart](#-morse-code-chart)

</div>

<img src="assets/divider.svg" alt="" width="100%">

<img src="assets/divider.svg" alt="" width="100%">

## 🎬 See It in Action

<div align="center">

<img src="assets/demo.svg" alt="Animated preview of the app translating SOS" width="90%">

<sub>Animated preview drawn from the app's layout</sub>

</div>

## ✨ Features

<table>
<tr>
<td align="center" width="33%">
<h1>🔁</h1>
<b>Two-Way Magic</b><br>
<sub>Text ⇄ Morse with a single click</sub>
</td>
<td align="center" width="33%">
<h1>🔊</h1>
<b>Real Beeps</b><br>
<sub>Dots and dashes at 1000 Hz</sub>
</td>
<td align="center" width="33%">
<h1>🗣️</h1>
<b>It Talks</b><br>
<sub>Decoded text is read aloud</sub>
</td>
</tr>
<tr>
<td align="center" width="33%">
<h1>💡</h1>
<b>Signal Light</b><br>
<sub>Glows green with every beep</sub>
</td>
<td align="center" width="33%">
<h1>🖍️</h1>
<b>Live Highlight</b><br>
<sub>Follows along with the sound</sub>
</td>
<td align="center" width="33%">
<h1>🎨</h1>
<b>Animated UI</b><br>
<sub>Fade-in, typing and hover effects</sub>
</td>
</tr>
</table>

<img src="assets/divider.svg" alt="" width="100%">

## 🚀 Quick Start

> [!IMPORTANT]
> This app runs on **Windows only**, because it uses `winsound`.

```bash
git clone https://github.com/<your-username>/advance-morse-translator.git
cd advance-morse-translator
pip install pyttsx3
python advance-morse-code-translator.py
```

<img src="assets/divider.svg" alt="" width="100%">

## 🎮 How to Use

**Text → Morse**
1. Type your message in the left box.
2. Click **TRANSLATE**.
3. Click **PLAY SOUND** to hear it and watch the light blink.

**Morse → Text**
1. Click `⇄` to switch modes.
2. Enter Morse code, with a **space** between letters and ` / ` between words.
3. Click **TRANSLATE**, then **PLAY SOUND** to hear it spoken.

### Example

```text
Input  :  HELLO WORLD
Output :  .... . .-.. .-.. --- / .-- --- .-. .-.. -..
```

<img src="assets/divider.svg" alt="" width="100%">

## ⚙️ How It Works

```mermaid
flowchart LR
    A[Your input] --> B{Mode?}
    B -->|Text to Morse| C[Morse dictionary]
    B -->|Morse to Text| D[Reverse dictionary]
    C --> E[Beeps + signal light]
    D --> F[Spoken voice]
```

### Sound timing

| Signal | Duration |
|---|---|
| Dot `.` | 150 ms beep |
| Dash `-` | 450 ms beep |
| Gap after each beep | 150 ms |
| Extra pause at a letter space | 300 ms |
| Extra pause at a word `/` | 700 ms |

<img src="assets/divider.svg" alt="" width="100%">

## 📖 Morse Code Chart

<details>
<summary><b>Click to open</b></summary>

| Char | Code | Char | Code | Char | Code |
|:-:|:-:|:-:|:-:|:-:|:-:|
| A | `.-` | M | `--` | Y | `-.--` |
| B | `-...` | N | `-.` | Z | `--..` |
| C | `-.-.` | O | `---` | 0 | `-----` |
| D | `-..` | P | `.--.` | 1 | `.----` |
| E | `.` | Q | `--.-` | 2 | `..---` |
| F | `..-.` | R | `.-.` | 3 | `...--` |
| G | `--.` | S | `...` | 4 | `....-` |
| H | `....` | T | `-` | 5 | `.....` |
| I | `..` | U | `..-` | 6 | `-....` |
| J | `.---` | V | `...-` | 7 | `--...` |
| K | `-.-` | W | `.--` | 8 | `---..` |
| L | `.-..` | X | `-..-` | 9 | `----.` |

</details>

<img src="assets/divider.svg" alt="" width="100%">

## 📝 Good to Know

- Letters, numbers and spaces are supported. Other characters show as `?`.
- Lowercase input works too. Decoded text comes out in capitals.

## 🛣️ Ideas for Later

- [ ] Punctuation support
- [ ] Cross-platform sound
- [ ] Speed and pitch controls
- [ ] Copy to clipboard button

<img src="assets/divider.svg" alt="" width="100%">

<div align="center">

**Made with ❤️ by Himanshu**, from the early days of my coding journey.

`.... .- .--. .--. -.-- / -.-. --- -.. .. -. --.`

⭐ Star this repo if you like it!

</div>
