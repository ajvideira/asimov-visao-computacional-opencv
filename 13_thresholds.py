import cv2
import numpy as np

cats = cv2.imread("assets/cats.jpg")
cv2.imshow("cats", cats)

gray = cv2.cvtColor(cats, cv2.COLOR_BGR2GRAY)
cv2.imshow("gray", gray)

_, threshold_binary = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
cv2.imshow("threshold_binary", threshold_binary)

threshold_adaptative_mean = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 9)
cv2.imshow("threshold_adaptative_mean", threshold_adaptative_mean)

threshold_adaptative_gaussian = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 9)
cv2.imshow("threshold_adaptative_gaussian", threshold_adaptative_gaussian)

cv2.waitKey(0)
cv2.destroyAllWindows()
