import cv2
image = cv2.imread("python.jpg")
print("image shape", image.shape)
image = cv2.line(image,(50,100),(200,100),(0,255,0),5) # (image, start_point, end_point, color(BGR), thickness)
cv2.imshow("Image with line",image)
cv2.waitKey(0)
cv2.destroyAllWindows()