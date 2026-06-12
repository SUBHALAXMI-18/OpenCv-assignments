import cv2

cap = cv2.VideoCapture(0)

blur_val = 3

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('w'):
        blur_val += 2
    elif key == ord('s'):
        blur_val -= 2

    # keep kernel odd and valid
    if blur_val < 3:
        blur_val = 3
    if blur_val % 2 == 0:
        blur_val += 1

    blurred = cv2.GaussianBlur(gray, (blur_val, blur_val), 0)
    edges = cv2.Canny(blurred, 50, 150)

    cv2.imshow("Edges", edges)

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()