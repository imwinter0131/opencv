# 400*600 (200, 200) <Screen>

import cv2
import numpy as np

img = np.zeros((400, 600, 3), dtype = np.uint8)

window_name = "Screen"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.imshow(window_name, img)
cv2.moveWindow(window_name, 200, 200)

pt1 = (50, 50)
pt2 = (550, 350)
green = (0, 255, 0)
thickness = 3
#cv2.line(img, pt1, pt2, green, thickness, cv2.LINE_AA)
#cv2.imshow(window_name, img)

def draw_line(event, x, y, flags, param):
    global pt1, pt2
    if event == cv2.EVENT_LBUTTONDOWN:
        pt1 = (x, y)
    elif event == cv2.EVENT_LBUTTONUP:
        pt2 = (x, y)
        cv2.line(img, pt1, pt2, green, thickness)  
        cv2.recktangle(img, pt1, pt2, green, thickness)
        cv2.imshow(window_name, img)

cv2.setMouseCallback(window_name, draw_line, param=None)
cv2.waitKey(0)

def onChange(x):
    img[:] = (x, x, x)
    cv2.imshow(window_name, img)

cv2.createTrackbar("Brightness", window_name, 0, 255, onChange)

cv2.waitKey(0)