# Reflective Border around an image
import cv2

img = cv2.imread("jerry.png")
borderedImage = cv2.copyMakeBorder(img, 50, 50, 50, 50, cv2.BORDER_REFLECT, value=1)

cv2.imshow("Bordered Image", borderedImage)
cv2.waitKey(0)
cv2.destroyAllWindows()
