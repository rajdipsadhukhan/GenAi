import cv2
image = input("enter the path of the image:")
image = cv2.imread(image)
if image is None:
    print("Could not open or find the image.")
else:
    print("Image loaded successfully.")
    print("To save image click 0 and to view image in grayScale click 1")
    a = int(input())
    if a == 0:
        path = input("Enter the path to save the image:")
        image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        cv2.imwrite(path,image)
    elif a == 1:
        image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        cv2.imshow("image showing",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

