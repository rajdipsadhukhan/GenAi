import cv2
image = cv2.imread("python.jpg",0)
cv2.imwrite("python_gray.png",image) 
if image is not None:
    cv2.imshow("Image showing",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not found")