import cv2
import numpy as np

# 1. INPUT IMAGE
img = cv2.imread("rs_2_image.png")

# Check image loaded or not
if img is None:
    print("Image load nahi hui, file name check karo!")
    exit()

# 2. SPLIT CHANNELS (B, G, R)
B, G, R = cv2.split(img)

# Show individual channels
cv2.imshow("Blue Channel", B)
cv2.imshow("Green Channel", G)
cv2.imshow("Red Channel", R)

# 3. REMOVE GREEN CHANNEL
G_removed = np.zeros_like(G)
# 4. MERGE AGAIN (WITHOUT GREEN)
merged_img = cv2.merge([B, G_removed, R])

# 5. DISPLAY RESULTS
cv2.imshow("Original Image", img)
cv2.imshow("Green Removed Image", merged_img)

# 6. SAVE OUTPUTS
cv2.imwrite("_____blue.png", B)
cv2.imwrite("_____green.png", G)
cv2.imwrite("_____red.png", R)
cv2.imwrite("_____no_green.png", merged_img)

cv2.waitKey(0)
cv2.destroyAllWindows()