
import dlib
import numpy as np
import face_recognition_models
import streamlit as st

from src.database.db import get_all_students


@st.cache_resource
def load_dlib_models():
    detector = dlib.get_frontal_face_detector()

    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )

    return detector, sp, facerec


def get_face_embeddings(image_np):
    detector, sp, facerec = load_dlib_models()

    # Ensure the image is in the expected format
    image_np = np.asarray(image_np, dtype=np.uint8)

    if image_np.ndim != 3 or image_np.shape[2] != 3:
        return []

    faces = detector(image_np, 1)
    encodings = []

    for face in faces:
        shape = sp(image_np, face)
        descriptor = facerec.compute_face_descriptor(
            image_np, shape, 1
        )
        encodings.append(np.array(descriptor, dtype=np.float64))

    return encodings


def train_classifier():
    # Clear cached recognition resources after registration
    st.cache_resource.clear()
    return True


def predict_attendance(class_image_np):
    encodings = get_face_embeddings(class_image_np)
    detected_student = {}

    if not encodings:
        return detected_student, [], 0

    students = get_all_students() or []

    # Collect valid saved face embeddings
    known_faces = []

    for student in students:
        embedding = student.get("face_embedding")

        if embedding is None:
            continue

        try:
            embedding = np.asarray(embedding, dtype=np.float64)

            if embedding.shape != (128,):
                continue

            if not np.all(np.isfinite(embedding)):
                continue

            known_faces.append(
                (int(student["student_id"]), embedding)
            )
        except (TypeError, ValueError, KeyError):
            continue

    all_ids = sorted({sid for sid, _ in known_faces})

    if not known_faces:
        return detected_student, all_ids, len(encodings)

    # Maximum distance for accepting a face match.
    # This is an initial value; validate it with real samples.
    threshold = 0.50

    for encoding in encodings:
        if not np.all(np.isfinite(encoding)):
            continue

        # Find the closest saved face embedding
        distances = [
            (sid, float(np.linalg.norm(embedding - encoding)))
            for sid, embedding in known_faces
        ]

        best_id, best_distance = min(
            distances, key=lambda item: item[1]
        )

        # Reject unknown faces
        if best_distance <= threshold:
            detected_student[best_id] = True

    return detected_student, all_ids, len(encodings)
