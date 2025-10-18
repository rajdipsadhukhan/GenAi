import cv2
print("Image flipping")
image = cv2.imread("python.jpg")
flipped_horizontally = cv2.flip(image, 1) # 1 for horizontal, 0 for vertical
flipped_vertically = cv2.flip(image, 0)
flipped_both = cv2.flip(image, -1) # Flip both horizontally and vertically
cv2.imshow("Original Image", image)
cv2.imshow("Flipped Horizontally", flipped_horizontally)
cv2.imshow("Flipped Vertically", flipped_vertically)
cv2.imshow("Flipped Both", flipped_both)
cv2.waitKey(0)
cv2.destroyAllWindows()
