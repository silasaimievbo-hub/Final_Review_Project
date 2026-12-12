import cv2
import pandas as pd
import numpy as np
import os

def process_video(video_path, output_csv):
    print(f"Processing: {video_path}")
    
    # Initialize OpenCV's built-in HOG person detector
    hog = cv2.HOGDescriptor()
    hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())
    
    cap = cv2.VideoCapture(video_path)
    data = []
    
    if not cap.isOpened():
        print(f"Error: Could not open video {video_path}")
        return

    frame_count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        frame_count += 1
        
        # Resize for faster processing
        frame = cv2.resize(frame, (640, 480))
        
        # Detect people in the frame
        boxes, weights = hog.detectMultiScale(frame, winStride=(8,8))
        
        if len(boxes) > 0:
            # Get the largest bounding box (the main subject)
            box = boxes[0]
            x, y, w, h = box
            
            # Use lower-body region to find knee/ankle horizontal separation
            lower_y = y + int(h * 0.75)
            ankle_y = y + int(h * 0.95)
            
            # Extract the pixel rows for the legs
            knee_row = frame[lower_y, x:x+w]
            ankle_row = frame[ankle_y, x:x+w]
            
            # Detect edges (silhouette) in the leg rows using grayscale variance
            gray_knee = cv2.cvtColor(knee_row.reshape(1, -1, 3), cv2.COLOR_BGR2GRAY)
            gray_ankle = cv2.cvtColor(ankle_row.reshape(1, -1, 3), cv2.COLOR_BGR2GRAY)
            
            # Calculate Knee Separation Ratio
            knee_spread = np.std(gray_knee)
            ankle_spread = np.std(gray_ankle)
            ratio = knee_spread / (ankle_spread + 1e-6)
            
            data.append({
                'frame': frame_count,
                'person_x': x,
                'person_w': w,
                'knee_spread': knee_spread,
                'ankle_spread': ankle_spread,
                'knee_separation_ratio': ratio
            })
            
    cap.release()
    df = pd.DataFrame(data)
    
    if not df.empty:
        df['ratio_smooth'] = df['knee_separation_ratio'].rolling(window=5, min_periods=1).median()
        
        df.to_csv(output_csv, index=False)
        print(f"Success! Saved {output_csv} - {len(df)} frames processed.")
        print(f"Average Knee Separation Ratio: {df['ratio_smooth'].mean():.3f}")
    else:
        print(f"No persons detected in {video_path}. Check lighting or camera angle.")

# --- EXECUTION BLOCK ---
if __name__ == "__main__":
    os.makedirs('outputs', exist_ok=True)
    process_video('data/raw_videos/test.mp4', 'outputs/test_results.csv')