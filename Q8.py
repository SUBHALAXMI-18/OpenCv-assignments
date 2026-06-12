'''import cv2
#Operation 1: Loading the image
frame = cv2.imread("robotvision.jpg")
# Operation 2: Converting color space
gray_frame = cv2.cvtColor(frame, cv2.COLORBGR2GRAY)
# Operation 3: Drawing a bounding box
cv2.rectangle(gray_frame, (10, 10), (100, 100), (0, 255, 0), 3)
# Operation 4: Displaying the result
cv2.imshow("Robot Vision", gray_frame)
cv2.waitKey(1)'''

print(option B and C are correct)

# a-> false : imreads loads BGR not RGB
#b-> true : grayscale image cannot show real green color properly
#c-> true: waitkey (1)is too small so window closes quickly
#d -> false : rectangle do not use centre rather it uses top-left and bottom-right