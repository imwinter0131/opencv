import cv2

win1 = "MyWindow"
win2 = "YourWindow"
cv2.namedWindow(win1, cv2.WINDOW_NORMAL)
img_path = "cat.jpg"

img = cv2.imread(img_path)
cv2.imshow(win1, img)
cv2.moveWindow(win1, 100, 100)
cv2.imshow(win2, img)
cv2.moveWindow(winname=win2, x=500, y=100)

clicked = False

def print_mouse_event(event, x, y, flags, param):
    global clicked
    if event == cv2.EVENT_LBUTTONDOWN:
        clicked = True
    if event == cv2.EVENT_MOUSEMOVE:
        if clicked:
            img[y, x] = (255, 0, 0)
            cv2.imshow(win1, img)
    if event == cv2.EVENT_LBUTTONUP:
        clicked = False

cv2.setMouseCallback(win1, print_mouse_event, param = "Hello")

print(cv2.WINDOW_NORMAL)
while True:
    key = cv2.waitKey(100)
    if key == 27: # ESC key to break
        break
