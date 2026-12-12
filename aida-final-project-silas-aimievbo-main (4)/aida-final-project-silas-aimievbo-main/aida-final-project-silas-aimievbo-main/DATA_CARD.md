# Data Card: Squat Video Dataset

## Dataset Overview
- **Total Clips:** 1 real video (83 frames) processed for feature extraction, expanded to a 150-sample synthetic dataset for baseline modeling.
- **Labels:** 0 (Neutral/Good Form), 1 (Valgus/Knees Caving).
- **Features Extracted:** Knee separation ratio, ankle spread variance, person bounding box width.

## Collection Process
- **Source:** Self-recorded phone video (Silas Aimievbo) at 1080p/4K.
- **Privacy:** No faces in frame. 
- **Provenance:** Video is owned by the developer and excluded from the Git repository.

## Preprocessing
- Video resized to 640x480 for OpenCV HOG detection.
- Pixel variance calculated on lower-body rows (75% and 95% down the bounding box).
- Data is smoothed using a rolling median (window=5) to reduce frame-by-frame jitter.