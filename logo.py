import cv2
import numpy as np
screen = np.zeros((512, 512, 3), np.uint8)

def draw_ring(x, y, r, color, thickness):
    cv2.circle(screen, (x, y), r, color, cv2.FILLED)
    cv2.circle(screen, (x, y), int(2*r/5), (0, 0, 0), cv2.FILLED)

    draw_ring(256, 256, 100, (255,0,0), 10)