import cv2
image = cv2.imread("python.jpg")
cropped_image = image[50:200, 100:300]
cv2.imshow("Original Image", image)
cv2.imshow("Cropped Image", cropped_image)
cv2.waitKey(0)
cv2.destroyAllWindows()