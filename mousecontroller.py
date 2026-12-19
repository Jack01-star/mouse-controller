import cv2
import time
import pyautogui
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from collections import deque

# --- CONFIGURATION ---
pyautogui.FAILSAFE = False
pos_buffer = deque(maxlen=5) 
cap = cv2.VideoCapture(0)
# Ensure this path matches your file structure
MODEL_PATH = r'E:\vs code files\OpenCV_Projects\hand_landmarker.task'

options = vision.HandLandmarkerOptions(base_options=python.BaseOptions(model_asset_path=MODEL_PATH), 
                                       running_mode=vision.RunningMode.VIDEO, num_hands=1)
detector = vision.HandLandmarker.create_from_options(options)

CONNECTIONS = [(0,1),(1,2),(2,3),(3,4),(0,5),(5,6),(6,7),(7,8),(5,9),(9,10),(10,11),(11,12),(9,13),(13,14),(14,15),(15,16),(13,17),(0,17),(17,18),(18,19),(19,20)]
last_click_time = 0
screen_w, screen_h = pyautogui.size()

print("System Active. Gestures: Index+Middle=RightClick, Thumb+Index=Click, Pinky=DoubleClick, Open=ScrollUp, Closed=ScrollDown.")

while True:
    ret, frame = cap.read()
    if not ret: break
    frame = cv2.flip(frame, 1)
    bg = cv2.GaussianBlur(frame, (25, 25), 0)
    
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    results = detector.detect_for_video(mp_image, int(cv2.getTickCount() / cv2.getTickFrequency() * 1000))
    
    points = []
    if results.hand_landmarks:
        for hand_landmarks in results.hand_landmarks:
            h, w, _ = frame.shape
            points = [(int(lm.x * w), int(lm.y * h)) for lm in hand_landmarks]
            for conn in CONNECTIONS: cv2.line(bg, points[conn[0]], points[conn[1]], (0, 255, 0), 2)
            for p in points: cv2.circle(bg, p, 6, (0, 200, 0), -1)

    if len(points) >= 21:
        # Movement: Smoothly track index finger
        pos_buffer.append((points[8][0], points[8][1]))
        avg_x = int(sum([p[0] for p in pos_buffer]) / len(pos_buffer))
        avg_y = int(sum([p[1] for p in pos_buffer]) / len(pos_buffer))
        pyautogui.moveTo(int(avg_x * screen_w / w), int(avg_y * screen_h / h))
        
        # --- LOGIC GATES ---
        fingers_up = [points[i][1] < points[i-2][1] for i in [8, 12, 16, 20]]
        dist_pinch = ((points[4][0]-points[8][0])**2 + (points[4][1]-points[8][1])**2)**2.5
        
        # 1. RIGHT CLICK (Index + Middle Up)
        if fingers_up[0] and fingers_up[1] and not fingers_up[2] and not fingers_up[3]:
            if time.time() - last_click_time > 0.5:
                pyautogui.rightClick()
                last_click_time = time.time()
        # 2. SINGLE CLICK (Thumb + Index Pinch)
           # --- DEBUGGING LOGIC ---
        # Print state every 10 frames to avoid console spam
        if int(time.time() * 10) % 2 == 0:
            print(f"Dist: {int(dist_pinch)} | Fingers: {fingers_up}")

        # FORCE PRIORITY: Check Click first, before everything else
        if dist_pinch < 50000000:
            print("Pinch detected! Checking time gate...")
            if time.time() - last_click_time > 0.5:
                print("CLICK EXECUTED")
                pyautogui.click()
                last_click_time = time.time()
        
        # Right Click
        elif fingers_up[0] and fingers_up[1] and not fingers_up[2] and not fingers_up[3]:
            pyautogui.rightClick()
            last_click_time = time.time()

        # ... (rest of your conditions)
        # 3. DOUBLE CLICK (Only Pinky Up)
        elif not fingers_up[0] and not fingers_up[1] and not fingers_up[2] and fingers_up[3]:
            if time.time() - last_click_time > 1.0:
                pyautogui.doubleClick()
                last_click_time = time.time()
        # 4. SCROLL UP (All Fingers Open)
        elif all(fingers_up):
            pyautogui.scroll(15)

        # 5. SCROLL DOWN (Only trigger if the sum of open fingers is 0)
        # This makes it a "hard" fist requirement.
        elif not any(fingers_up) and dist_pinch > 100000000: 
            pyautogui.scroll(-20)

    cv2.imshow("Pro Gesture Engine", bg)
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()
