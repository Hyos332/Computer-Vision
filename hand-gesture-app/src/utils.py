def initialize_hands_module():
    import mediapipe as mp
    hands = mp.solutions.hands.Hands(static_image_mode=False,
                                      max_num_hands=2,
                                      min_detection_confidence=0.7,
                                      min_tracking_confidence=0.5)
    return hands

def process_frame(frame, hands):
    import cv2
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)
    return results

def draw_hand_landmarks(frame, landmarks, connections):
    import cv2
    if landmarks:
        for landmark in landmarks.landmark:
            h, w, _ = frame.shape
            cx, cy = int(landmark.x * w), int(landmark.y * h)
            cv2.circle(frame, (cx, cy), 5, (0, 255, 0), -1)
        if connections:
            for connection in connections:
                start = landmarks.landmark[connection[0]]
                end = landmarks.landmark[connection[1]]
                h, w, _ = frame.shape
                start_point = (int(start.x * w), int(start.y * h))
                end_point = (int(end.x * w), int(end.y * h))
                cv2.line(frame, start_point, end_point, (255, 0, 0), 2)
    return frame