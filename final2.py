import cv2
from python_orb_slam3 import ORBExtractor


# Initialize video capture from ESP32-CAM
cap = cv2.VideoCapture("http://10.39.94.64/stream")

# ORB extractor
orb_extractor = ORBExtractor()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame from ESP32-CAM")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Extract keypoints and descriptors
    keypoints, descriptors = orb_extractor.detectAndCompute(gray)

    # Draw keypoints
    frame_with_keypoints = cv2.drawKeypoints(
        frame, keypoints, None, color=(0, 255, 0), flags=0
    )

    cv2.imshow('ESP32-CAM Keypoints', frame_with_keypoints)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC key to exit
        break

cap.release()
cv2.destroyAllWindows()

