import os
import time

import numpy as np
import pyttsx3
import streamlit as st
import tensorflow as tf
from PIL import Image


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Mask Detection",
    page_icon="😷",
    layout="wide",
)


# ============================================================
# PROJECT PATH
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "mask_model.h5"
)


# ============================================================
# LOAD MODEL
# ============================================================

@st.cache_resource
def load_mask_model():
    return tf.keras.models.load_model(
        MODEL_PATH
    )


# ============================================================
# CHECK MODEL
# ============================================================

if not os.path.exists(MODEL_PATH):

    st.error("Mask detection model was not found.")

    st.write("Expected location:")

    st.code(MODEL_PATH)

    st.stop()


try:

    model = load_mask_model()

except Exception as error:

    st.error(
        "Unable to load the mask detection model."
    )

    st.code(str(error))

    st.stop()


# ============================================================
# MODEL INPUT SIZE
# ============================================================

input_shape = model.input_shape

MODEL_HEIGHT = int(input_shape[1])
MODEL_WIDTH = int(input_shape[2])

MODEL_IMAGE_SIZE = (
    MODEL_WIDTH,
    MODEL_HEIGHT,
)


# ============================================================
# VOICE ENGINE
# ============================================================

@st.cache_resource
def create_voice_engine():

    return pyttsx3.init()


engine = create_voice_engine()


def speak(message):

    try:

        engine.say(message)
        engine.runAndWait()

    except Exception:
        pass


# ============================================================
# PAGE HEADER
# ============================================================

st.title("AI Face Mask Detection")

st.caption(
    "Upload a face image to analyze mask compliance using AI."
)

st.divider()


# ============================================================
# UPLOAD IMAGE
# ============================================================

uploaded_file = st.file_uploader(
    "Upload Face Image",
    type=[
        "jpg",
        "jpeg",
        "png",
    ],
)


# ============================================================
# IMAGE DETECTION
# ============================================================

if uploaded_file is not None:

    try:

        # ----------------------------------------------------
        # Open image and force RGB
        # ----------------------------------------------------

        image = Image.open(
            uploaded_file
        ).convert("RGB")


        # ----------------------------------------------------
        # Display image
        # ----------------------------------------------------

        image_column, result_column = st.columns(
            [1, 1],
            gap="large",
        )


        with image_column:

            st.subheader("Uploaded Image")

            st.image(
                image,
                use_container_width=True,
            )


        with result_column:

            st.subheader("Detection Result")

            with st.spinner(
                "AI is analyzing the image..."
            ):

                time.sleep(0.5)


                # ------------------------------------------------
                # Resize according to model
                # ------------------------------------------------

                processed_image = image.resize(
                    MODEL_IMAGE_SIZE
                )


                # ------------------------------------------------
                # Convert to NumPy
                # ------------------------------------------------

                image_array = np.asarray(
                    processed_image,
                    dtype=np.float32,
                )


                # ------------------------------------------------
                # Normalize
                # ------------------------------------------------

                image_array = (
                    image_array / 255.0
                )


                # ------------------------------------------------
                # Add batch dimension
                # ------------------------------------------------

                image_array = np.expand_dims(
                    image_array,
                    axis=0,
                )


                # ------------------------------------------------
                # Safety check
                # ------------------------------------------------

                if image_array.shape[-1] != 3:

                    st.error(
                        "Invalid image format. "
                        "The model requires RGB input."
                    )

                    st.stop()


                # ------------------------------------------------
                # Prediction
                # ------------------------------------------------

                prediction = model.predict(
                    image_array,
                    verbose=0,
                )


                prediction = np.asarray(
                    prediction
                )


                # =================================================
                # BINARY MODEL
                # =================================================

                if prediction.shape[-1] == 1:

                    probability = float(
                        prediction[0][0]
                    )


                    # Current model assumption:
                    #
                    # probability > 0.5
                    # = WITHOUT MASK
                    #
                    # probability <= 0.5
                    # = WITH MASK

                    if probability > 0.5:

                        result = "WITHOUT MASK"

                        confidence = (
                            probability * 100
                        )

                        is_safe = False

                    else:

                        result = "WITH MASK"

                        confidence = (
                            (1 - probability) * 100
                        )

                        is_safe = True


                # =================================================
                # MULTI-CLASS MODEL
                # =================================================

                else:

                    probabilities = prediction[0]

                    class_index = int(
                        np.argmax(
                            probabilities
                        )
                    )

                    confidence = float(
                        probabilities[
                            class_index
                        ]
                    ) * 100


                    # Current assumption:
                    #
                    # Class 0 = WITH MASK
                    # Class 1 = WITHOUT MASK

                    if class_index == 0:

                        result = "WITH MASK"

                        is_safe = True

                    else:

                        result = "WITHOUT MASK"

                        is_safe = False


                # =================================================
                # DISPLAY RESULT
                # =================================================

                st.metric(
                    "Confidence",
                    f"{confidence:.2f}%",
                )


                st.progress(
                    min(
                        max(
                            int(confidence),
                            0,
                        ),
                        100,
                    )
                )


                st.write("")


                if is_safe:

                    st.success(
                        f"SAFE — {result}"
                    )

                    speak(
                        "Mask detected successfully."
                    )

                else:

                    st.error(
                        f"DANGER — {result}"
                    )

                    st.warning(
                        "Please wear a mask."
                    )

                    speak(
                        "Warning. "
                        "Please wear a mask."
                    )


    except Exception as error:

        st.error(
            "Unable to process the image."
        )

        st.code(
            str(error)
        )


# ============================================================
# INITIAL MESSAGE
# ============================================================

else:

    st.info(
        "Upload a JPG, JPEG, or PNG image to start detection."
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Industrial Vision | AI Face Mask Detection | Version 1.0"
)