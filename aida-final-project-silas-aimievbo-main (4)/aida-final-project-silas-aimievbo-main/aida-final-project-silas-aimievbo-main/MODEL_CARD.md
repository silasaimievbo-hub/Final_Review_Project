# Model Card: Squat Knee Valgus Detector

## Model Details
- **Developer:** Silas Aimievbo
- **Model Type:** Random Forest Classifier (trained on biomechanical features).
- **Input:** Time-series joint coordinates extracted from phone video using OpenCV HOG.
- **Output:** Binary classification (0 = Good Squat, 1 = Valgus Squat).

## Intended Use
- **Primary User:** Group fitness instructors.
- **Use Case:** Reviewing recorded classes to identify members who need form check-ins. 
- **Out of Scope:** Real-time live-class detection, other movements (RDL, push-ups), and other form errors.

## Limitations
- **Camera Angle:** Highly sensitive to the frontal and 45-degree angles. If the camera is off-axis, the ratio will be inaccurate.
- **Lighting:** Poor lighting affects the HOG silhouette detection, potentially leading to false negatives.
- **Data Bias:** The current validation dataset is synthetic and based on a simplified biomechanical model. 

## Ethical Considerations
- **Privacy:** No faces are recorded (cropped). Videos are excluded from Git via `.gitignore`.
- **Consent:** All participants must consent to being recorded. 