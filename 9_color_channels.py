import cv2
import numpy as np

park = cv2.imread("assets/park.jpg")
cv2.imshow("Park", park)

blank = np.zeros(park.shape[:2], dtype="uint8")

b, g, r = cv2.split(park)
print(b.shape)
print(g.shape)
print(r.shape)

blue = cv2.merge([b, blank, blank])
cv2.imshow("Blue", blue)

green = cv2.merge([blank, g, blank])
cv2.imshow("Green", green)

red = cv2.merge([blank, blank, r])
cv2.imshow("Red", red)

img_merged = cv2.merge([b, g, r])
cv2.imshow("Merged Image", img_merged)

cv2.waitKey(0)