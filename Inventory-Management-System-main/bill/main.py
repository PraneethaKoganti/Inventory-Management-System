import os
import cv2
from cvzone.HandTrackingModule import HandDetector
import pygetwindow as gw
import tensorflow as tf
import sys

# Check if the model file exists
model_path = "gesture_model_1.h5"
if not os.path.exists(model_path):
    print(f"Error: Model file '{model_path}' not found.")
    print("Please train the model first using 'Cnn model-1 (1).py'.")
    sys.exit()

# Load the model
new_model = tf.keras.models.load_model(model_path)

# Parameters
width = 720
gestureThreshold = 150

# Camera Setup
cap = cv2.VideoCapture(0)
cap.set(3, width)

# Hand Detector
detectorHand = HandDetector(detectionCon=0.8, maxHands=1)

# List to keep track of minimized windows
minimized_windows = []

# Open the output file for writing
output_file = open('output.txt', 'w')

while True:
    # Get image frame
    success, img = cap.read()
    img = cv2.flip(img, 1)

    # Find the hand and its landmarks
    hands, img = detectorHand.findHands(img)

    if hands:  # If hand is detected
        hand = hands[0]
        cx, cy = hand["center"]
        lmList = hand["lmList"]
        fingers = detectorHand.fingersUp(hand)

        if cy <= gestureThreshold:
            # Pinch gesture: minimize active window
            if fingers == [1, 0, 0, 0, 1]:
                active_window = gw.getActiveWindow()
                if active_window and active_window not in minimized_windows:
                    active_window.minimize()
                    minimized_windows.append(active_window)
                    output_file.write("0\n")

            # Open palm: close active window
            elif fingers == [0, 1, 0, 0, 1]:
                active_window = gw.getActiveWindow()
                if active_window:
                    active_window.close()
                    output_file.write("1\n")

            # V sign: restore last minimized window
            elif fingers == [1, 1, 0, 0, 0]:
                if minimized_windows:
                    last_minimized = minimized_windows.pop()
                    last_minimized.restore()
                    output_file.write("2\n")

            # OK sign: maximize active window
            elif fingers == [1, 1, 0, 0, 1]:
                active_window = gw.getActiveWindow()
                if active_window:
                    active_window.maximize()
                    output_file.write("3\n")

    cv2.imshow("Camera", img)

    key = cv2.waitKey(1)
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
output_file.close()
