import streamlit as st
from api_calling import note_generator, quiz_generator, audio_transcription
from PIL import Image

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto maximum 3 images to Generate note summary and Quiz")
st.divider()

# Sidebars
with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your note",
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files=True
    )

    if images:
        if len(images) > 3:
            st.warning("Upload at max 3 images")
        else:
            st.subheader("Your Uploaded Images")

            col = st.columns(len(images))

            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    selectedOption = st.selectbox(
        "Enter The difficulty of your quiz",
        ("Easy", "Medium", "Hard"),
        index=None
    )

    if selectedOption:
        st.markdown(
            f"You Select **{selectedOption}** as difficulty of your quiz")

    submitted = st.button("Generate Quiz", type="primary")


# content section
if submitted:
    if not images:
        st.error("You must upload 1 image")
    if not selectedOption:
        st.error("You must need to select difficulty")

    if images and selectedOption:
        # Image convert into PIL Image for Gemini Friendly
        pilImages = []
        for img in images:
            pilImg = Image.open(img)
            pilImages.append(pilImg)

        # note container
        with st.container(border=True):
            st.subheader("Your Note")
            with st.spinner("AI is writting note for you..."):
                generated_note = ""
                try:
                    generated_note = note_generator(pilImages)
                    st.markdown(generated_note)
                except Exception:
                    st.warning("⚠️ Server is busy. Please try again in a moment.")

        # Audio Trans
        with st.container(border=True):
            st.subheader("Your Audio Transcription")
            with st.spinner("Audio Generating for you..."):

                generated_note = generated_note.replace("#", "")
                generated_note = generated_note.replace("*", "")
                generated_note = generated_note.replace("-", "")
                generated_note = generated_note.replace("_", "")
                generated_note = generated_note.replace("`", "")

                audio_transcript = audio_transcription(generated_note)
                st.audio(audio_transcript)

        # Quiz
        with st.container(border=True):
            st.subheader(f"Quiz {(selectedOption)} Level")
            with st.spinner("AI is Generating Quiz for you base on difficulty..."):
                try:
                    generated_quiz = quiz_generator(pilImages, selectedOption)
                    st.markdown(generated_quiz)
                except Exception:
                    st.warning("⚠️ Server is busy. Please try again in a moment.")