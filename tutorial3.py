import cv2
import numpy as np
import streamlit as st

st.title("Draw Rectangle on Image")

img_file = "cat.jpg"
img = cv2.imread(img_file, flags=cv2.IMREAD_GRAYSCALE)

st.image(img)

file_name = st.text_input("Press Enter to continue...")
def save_image(file_name):
    if file_name:
        cv2.imwrite(file_name, img)
        st.success(f"Image saved as {file_name}")
st.button("Save", key="save", on_click=save_image, args=(file_name,))

#img = np.full((400, 600, 3), 0, dtype = np.uint8)

#st.image(img, caption = "Draw a rectangle by clicking and dragging the mouse.")
#def change_brightness():
    #brightness = st.session_state.brightness
    #img[:] = brightness
    #st.image(img, caption = "Draw a rectangle by clicking and dragging the mouse.")

#st.slider("Brightness", min_value=0, max_value=255, value=50)