import cv2
image = cv2.imread('python.jpg',0) # 0 for gray scale, 1 for color
if image is not None:
    cv2.imshow("image showing",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("image not found")