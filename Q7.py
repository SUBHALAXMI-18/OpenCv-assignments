import cv2
import mediapipe as mp
import math

mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

led_on = False
prev_pinch = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            lm = handLms.landmark

            x1, y1 = int(lm[4].x * w), int(lm[4].y * h)   # thumb tip
            x2, y2 = int(lm[8].x * w), int(lm[8].y * h)   # index tip

            distance = math.hypot(x2 - x1, y2 - y1)

            # pinch detection
            pinch = distance < 40

            if pinch and not prev_pinch:
                led_on = not led_on

            prev_pinch = pinch

            color = (0, 255, 0) if led_on else (0, 0, 255)

            cv2.circle(frame, (100, 100), 30, color, -1)

            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("LED Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()