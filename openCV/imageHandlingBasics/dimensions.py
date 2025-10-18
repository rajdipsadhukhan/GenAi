import cv2
image = cv2.imread("python.jpg")
if image is not None:
    h,c,w = image.shape
    print("Height: ",h)
    print("Width: ",w)
    print("Channels: ",c)
    
else:
    print("Image not found")