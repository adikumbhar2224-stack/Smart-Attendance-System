# Face Recognition Attendance System

A high-quality, real-time attendance system built with Python, OpenCV, and the `face_recognition` library.

## 🚀 Features

- **Real-time Detection**: Uses webcam to detect faces instantly.
- **AI-Powered Recognition**: Leverages dlib's state-of-the-art face recognition (99.38% accuracy).
- **Automated Logging**: Saves attendance to `attendance.csv` with Name, Date, and Time.
- **Smart Duplication Check**: Won't mark the same person twice on the same day.
- **Visual Feedback**: Draws bounding boxes and names directly on the video feed.

## 📁 Project Structure

```text
FaceRecognitionAttendance/
├── venv/                 # Python 3.12 Virtual Environment
├── known_faces/          # Store images of people here (e.g., 'Abhishek.jpg')
├── main.py               # Main application logic
├── requirements.txt      # Project dependencies
└── attendance.csv        # Generated log of attendance
```

## 🛠️ Windows Setup Instructions

### 1. Install C++ Build Tools (Crucial)

The `face_recognition` library requires a C++ compiler.

- Download [Visual Studio Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/).
- Run the installer and select **"Desktop development with C++"**.
- This is mandatory for installing the `dlib` engine on Windows.

### 2. Set Up the Environment

We recommend using Python 3.12 for this project. If you have multiple Python versions, use the following:

```powershell
# Create virtual environment
py -3.12 -m venv venv

# Activate and Install dependencies
.\venv\Scripts\python.exe -m pip install --upgrade pip setuptools wheel cmake
.\venv\Scripts\python.exe -m pip install opencv-python pandas numpy face-recognition
```

### 3. Add Known Faces

Place images in the `known_faces` folder.

- **Important**: Rename the image file to the person's name (e.g., `Amitabh Bachchan.jpg`). The system uses the filename for the attendance record.

## ▶️ Running the System

Always run using the virtual environment's python:

```powershell
.\venv\Scripts\python.exe main.py
```

- **Exit**: Press `q` while the camera window is active to quit.
- **Log**: Check `attendance.csv` for the recorded entries.

## ⚠️ Troubleshooting

- **No faces recognized?** Ensure your photo in `known_faces` is clear and well-lit.
- **Slow Performance?** You can decrease the `FRAME_RESIZING` constant in `main.py`.
- **Dlib installation fails?** Double-check that "Desktop development with C++" is fully installed in Visual Studio.

---

_Created by Antigravity - AI Coding Assistant_
