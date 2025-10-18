import cv2
image = cv2.imread('python.jpg')
if image is None:
    print("Could not open or find the image.")
else:
    print("Image loaded successfully.")