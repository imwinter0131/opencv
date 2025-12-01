import cv2

img = cv2.imread('cat.jpeg')
img[:, :, 0] = 0
cv2.imshow("cat", img)
cv2.waitKey(0)