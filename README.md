# 🍓 Raspberry Pi Embedded Projects

A collection of beginner-to-intermediate embedded systems projects built with **Raspberry Pi**, written in **Python** using GPIO control. Each project demonstrates a different concept in hardware interfacing and real-time control.

---

## 📁 Projects

### 1. 💡 LED Blink
> Control a single LED to blink at a set interval using GPIO output.

The classic "Hello World" of embedded systems. This project sets up a GPIO pin as an output and toggles an LED on and off with a timed delay — demonstrating basic hardware control and the GPIO library setup on Raspberry Pi.

**Concepts covered:** GPIO output, time delays, basic circuit wiring

**Demo:**

https://github.com/Ommore5807/Pi_Embedded_Projects/assets/YOUR_ASSET_ID/LED_blink/demo.mp4

> 📌 *Replace the link above with your actual video path after uploading to the repo.*

---

### 2. 🎛️ LED User Input
> Control an LED using keyboard or button input from the user.

This project adds interactivity — the LED responds to user input in real time, either via a physical push button wired to a GPIO pin or a keyboard prompt in the terminal. Introduces the concept of reading digital inputs and building responsive embedded behavior.

**Concepts covered:** GPIO input, event-driven control, button debouncing, conditional logic

**Demo:**

https://github.com/Ommore5807/Pi_Embedded_Projects/assets/YOUR_ASSET_ID/LED_User_Input/demo.mp4

> 📌 *Replace the link above with your actual video path after uploading to the repo.*

---

### 3. 🔴🟡🟢 Multiple LED Control
> Control multiple LEDs simultaneously with patterns and sequencing.

Extends the single-LED setup to multiple outputs, demonstrating how to manage several GPIO pins at once. Includes patterns like sequential blinking, chasing effects, or simultaneous toggling — building toward more complex actuator control.

**Concepts covered:** Multi-pin GPIO control, timing patterns, hardware layout for multiple components

**Demo:**

https://github.com/Ommore5807/Pi_Embedded_Projects/assets/YOUR_ASSET_ID/Multiple_LED/demo.mp4

> 📌 *Replace the link above with your actual video path after uploading to the repo.*

---

## 🛠️ Hardware Required

| Component | Quantity |
|---|---|
| Raspberry Pi (any model) | 1 |
| LED | 1–5 |
| 220Ω Resistor | 1 per LED |
| Push Button (optional) | 1 |
| Breadboard | 1 |
| Jumper Wires | Several |

---

## ⚙️ Setup & Installation

1. **Clone the repo**
   ```bash
   git clone https://github.com/Ommore5807/Pi_Embedded_Projects.git
   cd Pi_Embedded_Projects
   ```

2. **Install dependencies** (RPi.GPIO is pre-installed on most Pi OS distributions)
   ```bash
   pip install RPi.GPIO
   ```

3. **Run a project**
   ```bash
   cd LED_blink
   python3 led_blink.py
   ```

> ⚠️ GPIO scripts require root or `gpio` group permissions. Use `sudo` if needed.

---

## 📄 Reference

See [`Raspberry Pi.pdf`](./Raspberry%20Pi.pdf) included in this repo for GPIO pinout diagrams and circuit reference used across all projects.

---

## 👤 Author

**Om Adikrao More**
Robotics Engineer | Texas A&M University M.S. Mechanical Engineering
[LinkedIn](https://linkedin.com/in/ommore) • [GitHub](https://github.com/Ommore5807) • ommore129@gmail.com

---

## 📜 License

This project is open-source and free to use for learning and personal projects.
