import cv2

image= cv2.imread(r"C:\Users\LOQ\OneDrive\projects\blurred photo\photo.jpg")

if image is None:
    print("Image not found, check the path.")
else:
    blurred= cv2.GaussianBlur(image, (151, 151), 0)
    cv2.imwrite(r"C:\Users\LOQ\OneDrive\projects\blurred photo\blurred_photo.jpg", blurred)
    print("Done.")