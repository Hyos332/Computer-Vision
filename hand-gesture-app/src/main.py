import cv2
import mediapipe as mp
from skeleton_drawer import SkeletonDrawer
import numpy as np

def is_open_hand(landmarks):
    tips = [8, 12, 16, 20]
    palm = 0
    return all(np.linalg.norm(np.array([landmarks[tip].x, landmarks[tip].y]) -
                              np.array([landmarks[palm].x, landmarks[palm].y])) > 0.18 for tip in tips)

def is_fist(landmarks):
    tips = [8, 12, 16, 20]
    palm = 0
    return all(np.linalg.norm(np.array([landmarks[tip].x, landmarks[tip].y]) -
                              np.array([landmarks[palm].x, landmarks[palm].y])) < 0.08 for tip in tips)

def main():
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
    cap = cv2.VideoCapture(0)
    skeleton_drawer = SkeletonDrawer()

    ret, frame = cap.read()
    h, w, _ = frame.shape
    canvas = np.zeros((h, w, 3), dtype=np.uint8)

    prev_x, prev_y = None, None
    brush_enabled = False
    last_gesture = None

    while cap.isOpened():
        success, image = cap.read()
        if not success:
            continue

        image = cv2.flip(image, 1)
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(image_rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                skeleton_drawer.draw_skeleton(image, hand_landmarks)
                landmarks = hand_landmarks.landmark

                # Detecta el gesto actual
                if is_open_hand(landmarks):
                    current_gesture = "open"
                elif is_fist(landmarks):
                    current_gesture = "fist"
                else:
                    current_gesture = "other"

                # Cambia el estado del pincel solo si el gesto cambió
                if last_gesture != current_gesture:
                    if current_gesture == "open":
                        brush_enabled = True
                    elif current_gesture == "fist":
                        brush_enabled = False
                    last_gesture = current_gesture

                index_tip = landmarks[8]
                x = int(index_tip.x * w)
                y = int(index_tip.y * h)

                cv2.circle(image, (x, y), 8, (255, 255, 0), -1)

                if brush_enabled and prev_x is not None and prev_y is not None:
                    cv2.line(canvas, (prev_x, prev_y), (x, y), (0, 0, 255), 5)

                prev_x, prev_y = x, y
        else:
            prev_x, prev_y = None, None

        img_out = cv2.addWeighted(image, 0.7, canvas, 0.7, 0)
        cv2.imshow('Draw with Index Finger', img_out)

        if cv2.waitKey(5) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()