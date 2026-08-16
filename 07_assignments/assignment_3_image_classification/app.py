import streamlit as st
import seaborn as sns
import numpy as np
import joblib
import cv2

model=joblib.load(open("crack_model.pkl","rb"))
st.title("Crack Image Prediction")

uploaded_image=st.file_uploader("Choose Image")
if uploaded_image is not None:
    file_bytes=np.asarray(bytearray(uploaded_image.read()),dtype=np.uint8)
    image=cv2.imdecode(file_bytes,1)
    st.image(image,caption="Uploaded Image",width=300)
    image=cv2.resize(image,(128,128))
    image=np.array(image)/255.0
    image=image.flatten()

    if st.button('Predict'):
        predction=model.predict([image])
        if predction[0]==0:
            result = "Crack"
        else:
            result = "Not Crack"
        st.success(f"Image Is : {result}")