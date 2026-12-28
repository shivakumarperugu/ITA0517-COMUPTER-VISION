
import cv2

# Read image
img = cv2.imread("input.jpg")

# Rotate 90 degrees
r90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# Rotate 180 degrees
r180 = cv2.rotate(img, cv2.ROTATE_180)

# Rotate 270 degrees
r270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

# Display images
cv2.imshow("90 Degree", r90)
cv2.imshow("180 Degree", r180)
cv2.imshow("270 Degree", r270)

# Save images
cv2.imwrite("rotate_90.jpg", r90)
cv2.imwrite("rotate_180.jpg", r180)
cv2.imwrite("rotate_270.jpg", r270)

print("Images rotated successfully!")

cv2.waitKey(0)
cv2.destroyAllWindows()
