import cv2
import os
import sys
import time
import numpy as np

CHARS = " .'`^,:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
WIDTH = 100
video = cv2.VideoCapture("video/vid08.mp4")
fps = video.get(cv2.CAP_PROP_FPS)
delay = 1 / fps if fps > 0 else 1 / 30
os.system("")
sys.stdout.write("\033[2J")
while True:
    ret, frame = video.read()
    # frame = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)
    if not ret:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    height = int(gray.shape[0] * WIDTH / gray.shape[1] * 0.45)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
    gray = clahe.apply(gray)
    kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ])
    gray = cv2.filter2D(gray, -1, kernel)
    WIDTH = 160
    height = int(gray.shape[0] * WIDTH / gray.shape[1] * 0.45)
    gray = cv2.resize(gray, (WIDTH, height), interpolation=cv2.INTER_AREA)
    output = []
    for row in gray:
        line = ""
        for pixel in row:
            index = int(pixel / 255 * (len(CHARS) - 1))
            line += CHARS[index]
        output.append(line)
    sys.stdout.write("\033[H")
    sys.stdout.write("\n".join(output))
    sys.stdout.flush()
    time.sleep(delay)
video.release()