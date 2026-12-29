import cv2
import numpy as np

cats = cv2.imread("assets/cats.jpg")
cv2.imshow("cats", cats)

cats_gray = cv2.cvtColor(cats, cv2.COLOR_BGR2GRAY)
cv2.imshow("cats_gray", cats_gray)

cats_blurred = cv2.GaussianBlur(cats_gray, (5, 5), cv2.BORDER_DEFAULT)
cv2.imshow("cats_blurred", cats_blurred)

canny = cv2.Canny(cats_blurred, 125, 175)
cv2.imshow("canny", canny)

contours, hierarchies = cv2.findContours(canny, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

blank_image = np.zeros(canny.shape, np.uint8)
cv2.drawContours(blank_image, contours, -1, 255, 1)
cv2.imshow("blank_image", blank_image)

cv2.waitKey(0)