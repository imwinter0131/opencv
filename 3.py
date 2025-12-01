import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt


img = cv.imread('data/opencv-logo.png')
assert img is not None

img_hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)

lower_blue = np.array([100,50,50])
upper_blue = np.array([120,255,255])
mask_blue = cv.inRange(img_hsv, lower_blue, upper_blue)
mask_blue_inv = cv.bitwise_not(mask_blue)

changed_color = np.ones_like(img)
changed_color[:] = (80, 100, 100)
changed_color = cv.cvtColor(changed_color, cv.COLOR_HSV2RGB)

a = cv.bitwise_and(changed_color, changed_color , mask = mask_blue)
b = cv.bitwise_and(img, img, mask = mask_blue_inv)
c = cv.add(a,b)

