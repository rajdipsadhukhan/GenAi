import cv2
image = cv2.imread("python.jpg")
image = cv2.rectangle(image,(50,100),(200,200),(0,255,0),5) # (image, start_point, end_point, color(BGR), thickness)
cv2.imshow("Image with rectangle",image)
cv2.waitKey(0)
cv2.destroyAllWindows() 