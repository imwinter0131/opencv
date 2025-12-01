import cv2 as cv
import numpy as np
window = "Window"
img = cv.imread('data/smarties.png', cv.IMREAD_GRAYSCALE)
cv.namedWindow(window)
cv.imshow(window, img)


def onChange(val):
    pass

cv.createTrackbar("thres1", window, 100, 1000, onChange)
cv.createTrackbar("thres2", window, 200, 1000, onChange)

while True:
    thres1 = cv.getTrackbarPos("thres1", window)
    thres2 = cv.getTrackbarPos("thres2", window)
    edges = cv.Canny(img, thres1, thres2)

    cv.imshow(window, edges)

    key = cv.waitKey(100)
    if key == 27: # ESC key to break
        break
cv.destroyAllWindows()