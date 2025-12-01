import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

window_name = 'Window'
img = cv.imread('data/sudoku.png')
point = []
new_img_size = (300, 300)

def pTransform(point):
    pts = np.float32(point)
    return pts


def onClick(event, x, y, flag, param):
    global point
    if event == cv.EVENT_LBUTTONDOWN:
        point.append((x, y))
        param['img'] = cv.circle(param['img'], (x, y), 3, param['color'], -1, cv.LINE_AA)
        cv.imshow(window_name, param['img'])

        if len(point) == 4:
            pts1 = np.pTransform(point)
            pts2 = np.float32([[0, 0], [300, 0], [0, 300], [300, 300]])

            M = cv.getPerspectiveTransform(pts1,pts2)
            dst = cv.warpPerspective(img,M,(300,300))
            print(point)
            point = []

cv.namedWindow(window_name)
cv.imshow(window_name, img)
cv.setMouseCallback(window_name, onClick, param={'img':img, 'color':(0, 0, 255)})

assert img is not None, "file could not be read, check with os.path.exists()"
rows,cols,ch = img.shape
 
pts1 = np.float32([[56,65],[368,52],[28,387],[389,390]])
pts2 = np.float32([[0,0],[300,0],[0,300],[300,300]])

while(True):
    key = cv.waitKey(1)
    if key == ord('q'):
        break

cv.destroyAllWindows()
 
plt.subplot(121),plt.imshow(img),plt.title('Input')
plt.subplot(122),plt.imshow(dst),plt.title('Output')
plt.show()