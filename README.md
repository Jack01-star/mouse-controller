# mouse-controller
Mouse Controller using the Hand Gestures 
# Mouse Controller using Hand Gestures

Control your computer's mouse cursor in real time using simple hand gestures captured through a standard webcam—no physical mouse or extra hardware required.

## 🌟 Why This Matters (Positive Use Cases)

- **Accessibility & Assistive Tech:** Helps people with limited hand mobility, tremors, arthritis, or motor disabilities navigate a computer without gripping or clicking a physical mouse.
- **Touchless & Hygienic Environments:** Ideal for hospitals, clinics, and labs where users need to view scans, charts, or documents without touching shared surfaces.
- **Presentations & Teaching:** Lets speakers and educators move the cursor, advance slides, and interact with content from across the room—no handheld clicker needed.
- **Kitchens & Workshops:** Allows cooks, mechanics, or makers with wet, messy, or gloved hands to scroll through recipes or manuals safely.
- **Ergonomics & Backup Input:** Reduces strain for users dealing with repetitive strain injury (RSI) or carpal tunnel, and works as a handy backup when a mouse or trackpad fails.

## ✨ Features

- Real-time hand landmark tracking via webcam
- Smooth cursor movement mapped to screen resolution
- Gesture-based left click, right click, and scrolling *(customize to match your code)*
- Lightweight and runs locally on standard hardware

## 🛠️ Tech Stack

- **Python 3.x**
- **OpenCV** (`opencv-python`) – webcam capture and visual feedback
- **MediaPipe** (`mediapipe`) – hand tracking and landmark detection
- **PyAutoGUI** (`pyautogui`) – controlling system mouse actions

*(Update or remove any libraries you didn't use.)*

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone [https://github.com/Jack01-star/mouse-controller.git](https://github.com/Jack01-star/mouse-controller.git)
cd mouse-controller
