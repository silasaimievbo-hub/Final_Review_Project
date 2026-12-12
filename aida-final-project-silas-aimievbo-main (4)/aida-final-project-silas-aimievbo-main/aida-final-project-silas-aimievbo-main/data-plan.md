# Data and Evidence Plan

## 1. Data Inventory & Provenance
- **Source:** Self-recorded phone video (1080p/4K). 
- **Subject:** Silas Aimievbo (primary) and consenting clients (if approved by Jomis).
- **Views:** Frontal (0°) and 45-degree angles.
- **Volume:** 50–150 short clips (5–10 seconds, 1–3 reps each).
- **Privacy:** No faces in frame (camera crops at the neck). Video files are excluded from Git via `.gitignore`.

## 2. Labeling Protocol
- **What is Knee Valgus?** The inward collapse of the knee relative to the hip and ankle during the squat descent or ascent.
- **Labeling Rule:** A clip is labeled `Valgus` (1) if the knee collapses inward beyond a normal tracking threshold for at least 3 consecutive frames during the rep. Otherwise, it is `Neutral` (0).
- **Quality Check:** A second rater (peer or colleague) will blind-review 20% of the clips to calculate inter-rater reliability.

## 3. Pipeline & Method
- **Tool:** Python, OpenCV (video processing), MediaPipe (pose estimation).
- **Metrics:** 
  - Frontal-plane knee angle (Hip-Knee-Ankle).
  - Knee Separation Ratio (Distance between knees / Distance between ankles).
- **Baseline:** A simple threshold-based heuristic on the knee angle. If the angle drops below X degrees or the ratio drops below Y, flag as valgus.
- **Advanced Model (if time permits):** Logistic Regression or Random Forest classifier trained on the extracted time-series joint coordinates.

## 4. Success and Quality Checks
- **Primary Metric:** Precision and Recall on a held-out test set of clips (split by clip, not by frame, to prevent data leakage).
- **Target:** Achieve >80% Recall (it is better to falsely flag a good rep than to miss a valgus rep, from a coaching perspective).
- **Error Analysis:** Visual review of false positives (e.g., camera angle issues) and false negatives (e.g., occlusion).