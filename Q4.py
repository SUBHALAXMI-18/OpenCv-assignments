import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Fix mirror (horizontal flip correction)
    frame = cv2.flip(frame, 1)

    h, w = frame.shape[:2]

    # half resolution + grayscale
    half = cv2.resize(frame, (w//2, h//2))
    gray = cv2.cvtColor(half, cv2.COLOR_BGR2GRAY)

    # quarter size base
    quarter = cv2.resize(frame, (w//2, h//2))

    # different transformations
    original = quarter
    flipped = cv2.flip(quarter, 0)  # vertical flip
    hsv = cv2.cvtColor(quarter, cv2.COLOR_BGR2HSV)

    b, g, r = cv2.split(quarter)
    red_only = cv2.merge([0*b, 0*g, r])

    top = cv2.hconcat([original, flipped])
    bottom = cv2.hconcat([hsv[:, :, 0:3], red_only])

    combined = cv2.vconcat([top, bottom])

    cv2.imshow("Multi View System", combined)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()