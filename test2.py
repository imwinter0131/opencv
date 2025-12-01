import numpy as np
import cv2

window_name = "Window1"
trackbar_name = "Line Thickness"
trackbar_min = 1
trackbar_max = 10
image = np.full((400, 600, 3), 255, dtype=np.uint8)

drawing = False
start_pt = None
thickness = 1

def on_trackbar(val):
    global thickness
    thickness = max(val, 1)

def draw_line_callback(event, x, y, flags, param):
    global drawing, start_pt, image, thickness

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        start_pt = (x, y)

    elif event == cv2.EVENT_LBUTTONUP:
        if drawing:
            end_pt = (x, y)

            cv2.line(image, start_pt, end_pt, (0, 0, 0), thickness)
            drawing = False

cv2.namedWindow(window_name)
cv2.setMouseCallback(window_name, draw_line_callback)
cv2.createTrackbar(trackbar_name, window_name, thickness, trackbar_max, on_trackbar)

while True:
    cv2.imshow(window_name, image)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or key == 27:
        break

#cv2.imshow(window_name, image)
#cv2.waitKey(0)
cv2.destroyAllWindows()