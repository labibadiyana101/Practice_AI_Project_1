import streamlit as st
from PIL import Image
from api_calling import generate_solution

#main section
st.title("Ask for solution")
st.subheader("Upload the image of your code error")

#sidebar section
with st.sidebar:  
    st.text("Controls")
    
    #image

    images = st.file_uploader(
        "Upload the photos of your code",
        type=['jpg','jpeg''png'],
        accept_multiple_files=True
    )

    if images:
        if (len(images)>3):
            st.error("You can't upload more than 3")
        else:
            st.subheader("Uploaded images")
            col = st.columns(len(images))

            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    pil_images = []

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    #selection
    selected_option = st.selectbox(
        "How you want to solve the problem",
        ("Hint","Solution with code"),
        index=None
    )

    pressed = st.button("Debug code",type="primary")

if pressed:
    if not images:
        st.error("You have to upload any image")
    if not selected_option:
        st.error("You have to select an solving way")
    if images and selected_option:
        with st.container(border=True):
            
            #API
            with st.spinner("AI is working for you"):
                solution = generate_solution(pil_images,selected_option)
                st.markdown(solution)