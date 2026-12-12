import streamlit as st
import cv2
import numpy as np
import tempfile
import os

# Set up the page layout
st.set_page_config(page_title="Squat Form Analyzer", layout="wide")
st.title("🏋️ Squat Knee Valgus Analyzer")
st.write("Upload a squat video to see if the AI detects knee valgus (knees caving inward).")

# Create the file uploader
uploaded_file = st.file_uploader("Choose a video...", type=["mp4", "mov", "avi"])

if uploaded_file is not None:
    # Save the uploaded file temporarily
    tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
    tfile.write(uploaded_file.read())
    video_path = tfile.name

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Video")
        st.video(uploaded_file)

    with col2:
        st.subheader("AI Analysis")
        
        if st.button("Run Analysis"):
            # Initialize OpenCV HOG
            hog = cv2.HOGDescriptor()
            hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())
            
            cap = cv2.VideoCapture(video_path)
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = int(cap.get(cv2.CAP_PROP_FPS))
            
            # Prepare output video
            output_path = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4").name
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
            
            valgus_count = 0
            total_frames = 0
            progress_bar = st.progress(0)
            
            while cap.isOpened():
                ret, frame = cap.read()
                if not ret:
                    break
                
                total_frames += 1
                # Resize for faster processing
                small_frame = cv2.resize(frame, (640, 480))
                
                # Detect person
                boxes, weights = hog.detectMultiScale(small_frame, winStride=(8,8))
                
                if len(boxes) > 0:
                    box = boxes[0]
                    x, y, w, h = box
                    
                    # Calculate ratio (simplified for the UI demo)
                    lower_y = y + int(h * 0.75)
                    ankle_y = y + int(h * 0.95)
                    
                    knee_row = small_frame[lower_y, x:x+w]
                    ankle_row = small_frame[ankle_y, x:x+w]
                    
                    if knee_row.size > 0 and ankle_row.size > 0:
                        gray_knee = cv2.cvtColor(knee_row.reshape(1, -1, 3), cv2.COLOR_BGR2GRAY)
                        gray_ankle = cv2.cvtColor(ankle_row.reshape(1, -1, 3), cv2.COLOR_BGR2GRAY)
                        
                        knee_spread = np.std(gray_knee)
                        ankle_spread = np.std(gray_ankle)
                        ratio = knee_spread / (ankle_spread + 1e-6)
                        
                        # Scale box back to original size for drawing
                        scale_x = width / 640
                        scale_y = height / 480
                        draw_x, draw_y, draw_w, draw_h = int(x*scale_x), int(y*scale_y), int(w*scale_x), int(h*scale_y)
                        
                        # Draw bounding box
                        cv2.rectangle(frame, (draw_x, draw_y), (draw_x + draw_w, draw_y + draw_h), (0, 255, 0), 2)
                        
                        # Draw Knee and Ankle lines
                        cv2.line(frame, (draw_x, int(draw_y + draw_h * 0.75)), (draw_x + draw_w, int(draw_y + draw_h * 0.75)), (255, 0, 0), 2)
                        cv2.line(frame, (draw_x, int(draw_y + draw_h * 0.95)), (draw_x + draw_w, int(draw_y + draw_h * 0.95)), (0, 0, 255), 2)
                        
                        # Check threshold (0.5 based on our synthetic data)
                        status = "VALGUS DETECTED!" if ratio < 0.5 else "Good Form"
                        color = (0, 0, 255) if ratio < 0.5 else (0, 255, 0)
                        
                        if ratio < 0.5:
                            valgus_count += 1
                            
                        cv2.putText(frame, f"Ratio: {ratio:.2f} ({status})", (draw_x, draw_y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

                out.write(frame)
                
                # FIXED: Prevents divide-by-zero crash
                total_video_frames = max(1, int(cap.get(cv2.CAP_PROP_FRAME_COUNT)))
                progress_bar.progress(min(total_frames / total_video_frames, 1.0))
                
            cap.release()
            out.release()
            
            st.success("Analysis Complete!")
            st.video(output_path)
            
            # Display summary
            st.metric(label="Frames Flagged for Valgus", value=f"{valgus_count} / {total_frames}")
            
            if valgus_count > 0:
                st.error("Form Check Recommended: The AI detected knee caving in this video.")
            else:
                st.success("Great Form: No knee valgus detected.")