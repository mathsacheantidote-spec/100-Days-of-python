"""Create a Screen recorder using Python
Last Updated :
5 Aug, 2026
A screen recorder captures the activities performed on a computer screen and saves them as a video. Using Python, you can build a screen recorder with PyAutoGUI for taking screenshots, NumPy for processing image frames, and OpenCV for creating the video.

Prerequisites
Install the required libraries before running the program

PyAutoGUI: Captures screenshots of the screen.
NumPy: Converts screenshots into arrays for processing.
OpenCV: Handles video creation and frame processing.
pip install numpy pyautogui opencv-python

Working of Screen Recorder
Capture the Screen: The program continuously takes screenshots using PyAutoGUI.
Convert Screenshots to Frames: Each screenshot is converted into a NumPy array that can be processed by OpenCV.
Write Frames to a Video: OpenCV stores the captured frames in a video file using a specified codec and frame rate.
Display Live Preview (Optional): A preview window shows the recording while it is in progress.
Stop Recording: Pressing the q key stops the recording and saves the video."""

import pyautogui
import numpy as np
import cv2


resolution = (1920, 1080)
codec = cv2.VideoWriter_fourcc(*"XVID")
filename = "recording.avi"
fps = 60
out = cv2.VideoWriter(filename, codec, fps, resolution)

cv2.namedWindow("Live", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Live", 480, 270)

while True:
    img = pyautogui.screenshot()
    frame = np.array(img)
    frame = cv2.cvtColorTwoPlane(frame , cv2.color_bgr2rgb)
    out.write(frame)
    cv2.imshow('Live', frame)
    if cv2.waitKey(1) == ord('q'):
        break

out.release()
cv2.destroyAllWindows()
