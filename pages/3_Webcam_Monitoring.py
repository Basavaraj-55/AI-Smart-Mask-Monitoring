import os

import cv2
import numpy as np
import streamlit as st
from tensorflow.keras.models import load_model


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Webcam Monitoring",
    page_icon="📷",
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
    return load_model(MODEL_PATH)


if not os.path.exists(MODEL_PATH):

    st.error("Mask detection model not found.")

    st.write(
        "Expected location:"
    )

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
# GET MODEL INPUT SIZE AUTOMATICALLY
# ============================================================

input_shape = model.input_shape

MODEL_HEIGHT = int(input_shape[1])
MODEL_WIDTH = int(input_shape[2])

IMAGE_SIZE = (
    MODEL_WIDTH,
    MODEL_HEIGHT
)


# ============================================================
# FACE DETECTOR
# ============================================================

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades
    + "haarcascade_frontalface_default.xml"
)


# ============================================================
# PAGE HEADER
# ============================================================

st.title("Webcam Monitoring")

st.caption(
    "Real-time AI-powered face mask compliance monitoring"
)

st.divider()


# ============================================================
# CAMERA CONTROL
# ============================================================

start_camera = st.button(
    "▶ Start Camera",
    type="primary",
)


# ============================================================
# CAMERA DISPLAY
# ============================================================

camera_placeholder = st.empty()


# ============================================================
# START WEBCAM
# ============================================================

if start_camera:

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():

        st.error(
            "Unable to access the webcam."
        )

        st.info(
            "Check that your webcam is connected "
            "and not being used by another application."
        )

        st.stop()


    try:

        while True:

            success, frame = camera.read()

            if not success:
                break


            # ------------------------------------------------
            # Mirror the webcam
            # ------------------------------------------------

            frame = cv2.flip(
                frame,
                1
            )


            # ------------------------------------------------
            # Face detection
            # ------------------------------------------------

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            faces = face_detector.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(80, 80)
            )


            person_without_mask = False


            # =================================================
            # PROCESS EACH FACE
            # =================================================

            for (x, y, w, h) in faces:

                face = frame[
                    y:y + h,
                    x:x + w
                ]


                if face.size == 0:
                    continue


                # ------------------------------------------------
                # Prepare image
                # ------------------------------------------------

                face_rgb = cv2.cvtColor(
                    face,
                    cv2.COLOR_BGR2RGB
                )

                face_resized = cv2.resize(
                    face_rgb,
                    IMAGE_SIZE
                )

                face_array = (
                    face_resized.astype(
                        np.float32
                    ) / 255.0
                )

                face_array = np.expand_dims(
                    face_array,
                    axis=0
                )


                # ------------------------------------------------
                # AI prediction
                # ------------------------------------------------

                prediction = model.predict(
                    face_array,
                    verbose=0
                )

                prediction = np.asarray(
                    prediction
                )


                # =================================================
                # CLASSIFICATION
                # =================================================

                if prediction.shape[-1] == 1:

                    probability = float(
                        prediction[0][0]
                    )

                    if probability >= 0.5:

                        mask_detected = True
                        confidence = probability

                    else:

                        mask_detected = False
                        confidence = 1.0 - probability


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
                    )

                    # ------------------------------------------------
                    # Current assumption:
                    # Class 0 = Mask
                    # Class 1 = No Mask
                    # ------------------------------------------------

                    mask_detected = (
                        class_index == 0
                    )


                # =================================================
                # SAFE
                # =================================================

                if mask_detected:

                    status = "SAFE"

                    message = (
                        f"MASK DETECTED "
                        f"{confidence * 100:.0f}%"
                    )

                    color = (
                        0,
                        200,
                        0
                    )


                # =================================================
                # DANGER
                # =================================================

                else:

                    status = "DANGER"

                    message = (
                        f"NOT WEARING MASK "
                        f"{confidence * 100:.0f}%"
                    )

                    color = (
                        0,
                        0,
                        255
                    )

                    person_without_mask = True


                # =================================================
                # FACE CIRCLE
                # =================================================

                center_x = x + w // 2
                center_y = y + h // 2

                radius = int(
                    min(w, h) * 0.55
                )

                radius = max(
                    radius,
                    45
                )

                cv2.circle(
                    frame,
                    (center_x, center_y),
                    radius,
                    color,
                    4
                )


                # =================================================
                # STATUS TEXT
                # =================================================

                cv2.putText(
                    frame,
                    status,
                    (
                        center_x - 45,
                        center_y
                    ),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.75,
                    color,
                    2,
                    cv2.LINE_AA
                )


                # =================================================
                # MASK RESULT
                # =================================================

                cv2.putText(
                    frame,
                    message,
                    (
                        x,
                        max(y - 15, 30)
                    ),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    color,
                    2,
                    cv2.LINE_AA
                )


            # =====================================================
            # GLOBAL STATUS
            # =====================================================

            if person_without_mask:

                cv2.putText(
                    frame,
                    "DANGER",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.0,
                    (0, 0, 255),
                    3,
                    cv2.LINE_AA
                )

                cv2.putText(
                    frame,
                    "PERSON NOT WEARING MASK",
                    (20, 75),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 0, 255),
                    2,
                    cv2.LINE_AA
                )


            elif len(faces) > 0:

                cv2.putText(
                    frame,
                    "SAFE",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.0,
                    (0, 180, 0),
                    3,
                    cv2.LINE_AA
                )

                cv2.putText(
                    frame,
                    "MASK DETECTED",
                    (20, 75),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 180, 0),
                    2,
                    cv2.LINE_AA
                )


            else:

                cv2.putText(
                    frame,
                    "NO PERSON DETECTED",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (150, 150, 150),
                    2,
                    cv2.LINE_AA
                )


            # =================================================
            # DISPLAY CAMERA
            # =================================================

            camera_placeholder.image(
                cv2.cvtColor(
                    frame,
                    cv2.COLOR_BGR2RGB
                ),
                channels="RGB",
                use_container_width=True
            )


    finally:

        camera.release()