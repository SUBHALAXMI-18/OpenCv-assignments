import cv2

# STEP 1: IMAGE INPUT
img = cv2.imread("image_rs_1.jpeg")

# check image
if img is None:
    print("Image not found! Check file name/path")
    exit()

#  NOISE REMOVAL
denoised = cv2.medianBlur(img, 5)

#  PIXEL CALCULATION
h, w, c = img.shape
total_pixels = img.size   # h * w * c

print("Height:", h)
print("Width:", w)
print("Channels:", c)
print("Total pixels:", total_pixels)

# STEP 4: OUTPUT SHOW
cv2.imshow("Original Image", img)
cv2.imshow("Denoised Image", denoised)

cv2.waitKey(0)
cv2.destroyAllWindows()