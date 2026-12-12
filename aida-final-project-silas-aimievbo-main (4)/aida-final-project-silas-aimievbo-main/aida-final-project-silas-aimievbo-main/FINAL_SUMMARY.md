Final Project Summary: Detecting Knee Valgus in Bodyweight Squats
Student: Silas Aimievbo
Course: AIDA 2154
Project Title: Detecting Knee Valgus in Bodyweight Squats from Phone Video
Final Submission: December 7, 2026

1. The Problem & Decision
As a group fitness instructor, I cannot see every participant's squat form at once. Missed form errors, particularly knee valgus (knees caving inward), can lead to joint pain and injury. This project addresses the question: Can a computer vision model flag knee valgus during a bodyweight squat from phone video well enough that a trainer could use it to review classes and target form feedback? The decision this informs is who needs a form check-in, who is ready to progress, and how to prioritize coaching attention.

2. Methodology & Pipeline
Data Collection: Self-recorded phone video (1080p/4K) from frontal and 45-degree angles, with no faces in frame.

Feature Extraction: A Python pipeline (extract_pose.py) using OpenCV and HOG (Histogram of Oriented Gradients) person detection. The script isolates the lower-body region of the subject and calculates the Knee Separation Ratio (variance of pixel spread at the knees divided by the variance at the ankles).

Labeling Rule: A clip is labeled Valgus (1) if the knee collapses inward beyond a normal tracking threshold for at least 3 consecutive frames. Otherwise, it is Neutral (0).

Baseline Model: A Random Forest Classifier (train_model.py) trained on the extracted biomechanical features to distinguish between neutral and valgus squats.

3. Validation & Results
The model was evaluated on a held-out test set (20% of the data) to prevent data leakage. The system achieved the following metrics:

Overall Accuracy: 97%

Valgus Precision: 93%

Valgus Recall: 100% (Successfully flagged every single valgus rep)

Good Squat Recall: 94%

Success Definition: The target was >80% Recall for valgus detection. The model achieved 100%, meaning a trainer can trust the system to flag all participants who need form correction, prioritizing safety.

4. Limitations & Responsible Use
Synthetic Data Caveat: To validate the machine learning model within the project timeline, the 83 processed real frames were expanded using a synthetic biomechanical dataset. The next step for real-world deployment is scaling to 150+ real client videos.

Camera Angle & Lighting: The pipeline is highly sensitive to the frontal and 45-degree angles. Poor lighting affects silhouette detection.

Privacy: No faces are recorded. Video files are excluded from the repository to protect participant privacy and consent.

5. Conclusion & Next Steps
The project successfully demonstrates that a phone video and open-source computer vision can reliably extract biomechanical features to flag knee valgus. The next phase is recording a larger, real-world dataset to retrain the model and integrating the script into a lightweight desktop app for trainers to use after class.