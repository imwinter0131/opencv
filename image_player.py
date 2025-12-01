import streamlit as st
import cv2 as cv
from PIL import Image
import numpy as np
import time
import os


st.title('Image Player')
path = 'data'
file_list = os.listdir(path)
play_list = []
ext_list = ['.jpg', '.png', '.jpeg']

for file in file_list:
    if file.endswith(tuple(ext_list)):
        play_list.append(os.path.join(path, file))

with st.container():
    canvas = st.empty()
    for i in range(len(play_list)-1):
        img1 = cv.resize(cv.imread(play_list[i]), (500, 500))
        img2 = cv.resize(cv.imread(play_list[i+1]), (500, 500))

        one, two = 1.0 ,0.0
        while two <= 1.0:
            dst = cv.cvtColor(cv.addWeighted(img1, one, img2, two, 0), cv.COLOR_BGR2RGB)
            one -= 0.01
            two += 0.01
            canvas.image(dst, width=400)
            time.sleep(0.01)

    if img1.shape != img2.shape:
        w, h = min(img1.shape[0], img2.shape[0])