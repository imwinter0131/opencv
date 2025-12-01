import numpy as np
import cv2

window_name = "Window1"
image = np.full((400, 600, 3), 255, dtype=np.uint8)

cv2.circle(image, (300, 200), 30, (255, 0, 0), -1)
cv2.putText(image, "Circle", (270, 208), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)

cv2.rectangle(image, (100, 100), (200, 200), (0, 0, 255), -1)
cv2.putText(image, "Rectangle", (100, 155), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)

triangle =  np.array([[400, 300], [550, 350], [450, 150]], np.int32)
cv2.fillPoly(image, [triangle], (0, 255, 0))
cv2.putText(image, "Triangle", (420, 280), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1)

cv2.imshow(window_name, image)

while True:
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()

