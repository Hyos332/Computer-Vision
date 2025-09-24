import math


class GestureRecognizer:
    def __init__(self, hand_landmarks):
        # Convierte los landmarks de MediaPipe a una lista de coordenadas
        self.landmarks = [(lm.x, lm.y, lm.z) for lm in hand_landmarks.landmark]

    def distance(self, idx1, idx2):
        x1, y1, _ = self.landmarks[idx1]
        x2, y2, _ = self.landmarks[idx2]
        return math.hypot(x2 - x1, y2 - y1)

    def is_fist(self):
        # Todas las puntas de los dedos cerca de la palma
        tips = [8, 12, 16, 20]
        palm = 0
        return all(self.distance(tip, palm) < 0.08 for tip in tips)

    def is_open_hand(self):
        # Todas las puntas de los dedos lejos de la palma
        tips = [8, 12, 16, 20]
        palm = 0
        return all(self.distance(tip, palm) > 0.18 for tip in tips)

    def is_thumbs_up(self):
        # Pulgar extendido hacia arriba, otros dedos doblados
        thumb_tip = self.landmarks[4]
        thumb_ip = self.landmarks[3]
        palm = self.landmarks[0]
        # Pulgar arriba y lejos de la palma
        thumb_up = thumb_tip[1] < palm[1] and self.distance(4, 0) > 0.13
        # Otros dedos doblados
        folded = all(self.landmarks[tip][1] > self.landmarks[0][1] for tip in [8, 12, 16, 20])
        return thumb_up and folded

    def is_two_fingers_v(self):
        # Índice y medio extendidos, anular y meñique doblados
        palm = self.landmarks[0]
        index_up = self.landmarks[8][1] < palm[1] and self.distance(8, 0) > 0.15
        middle_up = self.landmarks[12][1] < palm[1] and self.distance(12, 0) > 0.15
        ring_folded = self.landmarks[16][1] > palm[1]
        pinky_folded = self.landmarks[20][1] > palm[1]
        return index_up and middle_up and ring_folded and pinky_folded

    # Puedes mejorar los otros gestos siguiendo este patrón...

    def recognize_gesture(self):
        if self.is_fist():
            return "closed_fist"
        elif self.is_open_hand():
            return "open_hand"
        elif self.is_thumbs_up():
            return "thumbs_up"
        elif self.is_two_fingers_v():
            return "two_fingers"
        # ...otros gestos...
        return "unknown"