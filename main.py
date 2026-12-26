import cv2
import face_recognition
import os
import numpy as np
import pandas as pd
from datetime import datetime
import sys


KNOWN_FACES_DIR = "known_faces"
ATTENDANCE_FILE = "attendance.csv"
TOLERANCE = 0.6  # Face matching strictness 
FRAME_RESIZING = 0.25  # Speed up processing in frames

class FaceRecognitionAttendance:
    def __init__(self):
        self.known_face_encodings = []
        self.known_face_names = []
        self.load_known_faces()

    def load_known_faces(self):
        """Loads images from known_faces folder and encodes them."""
        print("[INFO] Loading known faces...")
        if not os.path.exists(KNOWN_FACES_DIR):
            os.makedirs(KNOWN_FACES_DIR)
            print(f"[WARNING] Created {KNOWN_FACES_DIR} directory. Please add images there.")
            return

        for filename in os.listdir(KNOWN_FACES_DIR):
            if filename.endswith((".jpg", ".png", ".jpeg")):
                path = os.path.join(KNOWN_FACES_DIR, filename)
                try:
                    image = face_recognition.load_image_file(path)
                    encoding = face_recognition.face_encodings(image)[0]
                    
                    self.known_face_encodings.append(encoding)  
                    # Save Names
                    self.known_face_names.append(os.path.splitext(filename)[0])
                    print(f"[SUCCESS] Loaded: {filename}")
                except Exception as e:
                    print(f"[ERROR] Could not load {filename}: {e}")

        if not self.known_face_encodings:
            print("[WARNING] No known faces loaded. The system will detect faces but won't recognize anyone.")

    def mark_attendance(self, name):
        """Records the name and timestamp in a CSV file, preventing duplicates for the same day."""
        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")

        # Create file if it doesn't exist
        if not os.path.exists(ATTENDANCE_FILE):
            df = pd.DataFrame(columns=["Name", "Date", "Time"])
            df.to_csv(ATTENDANCE_FILE, index=False)

        # Read existing attendance
        df = pd.read_csv(ATTENDANCE_FILE)

        # Check for duplicate entry today
        duplicate = df[(df["Name"] == name) & (df["Date"] == date_str)]
        
        if duplicate.empty:
            new_entry = pd.DataFrame([[name, date_str, time_str]], columns=["Name", "Date", "Time"])
            df = pd.concat([df, new_entry], ignore_index=True)
            df.to_csv(ATTENDANCE_FILE, index=False)
            print(f"[ATTENDANCE] Marked for {name} at {time_str}")
            return True
        return False

    def run(self):
        """Starts the webcam and performs real-time face recognition."""
        print("[INFO] Starting webcam...")
        video_capture = cv2.VideoCapture(0)

        if not video_capture.isOpened():
            print("[ERROR] Could not open webcam. Ensure it's connected and not used by another app.")
            return

        print("[INFO] Press 'q' to quit.")

        while True:
            ret, frame = video_capture.read()
            if not ret:
                print("[ERROR] Failed to grab frame.")
                break

            # Resize frame for faster processing
            small_frame = cv2.resize(frame, (0, 0), fx=FRAME_RESIZING, fy=FRAME_RESIZING)
            # Convert BGR (OpenCV) to RGB (face_recognition)
            rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

            # Find all face locations and encodings in the current frame
            face_locations = face_recognition.face_locations(rgb_small_frame)
            face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

            for face_encoding, face_location in zip(face_encodings, face_locations):
                # Compare face with known faces
                matches = face_recognition.compare_faces(self.known_face_encodings, face_encoding, tolerance=TOLERANCE)
                name = "Unknown"

                # Use the known face with the smallest distance
                face_distances = face_recognition.face_distance(self.known_face_encodings, face_encoding)
                if len(face_distances) > 0:
                    best_match_index = np.argmin(face_distances)
                    if matches[best_match_index]:
                        name = self.known_face_names[best_match_index]
                        self.mark_attendance(name)

                # Draw a box around the face
                top, right, bottom, left = face_location
                # Scale back up face locations
                top *= int(1/FRAME_RESIZING)
                right *= int(1/FRAME_RESIZING)
                bottom *= int(1/FRAME_RESIZING)
                left *= int(1/FRAME_RESIZING)

                # Color: Green if recognized, Red if unknown
                color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
                
                # Draw box
                cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
                # Draw label
                cv2.rectangle(frame, (left, bottom - 35), (right, bottom), color, cv2.FILLED)
                font = cv2.FONT_HERSHEY_DUPLEX
                cv2.putText(frame, name, (left + 6, bottom - 6), font, 0.8, (255, 255, 255), 1)

            # Display the resulting image
            cv2.imshow('Face Recognition Attendance System', frame)

            # Hit 'q' on the keyboard to quit!
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        # Release webcam and close windows
        video_capture.release()
        cv2.destroyAllWindows()
        print("[INFO] System closed.")

if __name__ == "__main__":
    try:
        app = FaceRecognitionAttendance()
        app.run()
    except Exception as e:
        print(f"[CRITICAL ERROR] {e}")
        sys.exit(1)
