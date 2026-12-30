import cv2
import numpy as np

cats = cv2.imread("assets/cats.jpg")
cv2.imshow("cats", cats)

blank = np.zeros(cats.shape[:2], dtype=np.uint8)
cv2.imshow("blank", blank)

circle = cv2.circle(blank.copy(), (blank.shape[1]//2 + 45, blank.shape[0]//2), 100, 255, -1)
cv2.imshow("circle", circle)

rectangle = cv2.rectangle(blank.copy(), (30, 30), (370, 370), 255, -1)
cv2.imshow("rectangle", rectangle)

mask1 = cv2.bitwise_and(circle, rectangle)
mask2 = cv2.bitwise_or(circle, rectangle)
mask3 = cv2.bitwise_not(circle)

cv2.imshow("mask1", mask1)
cv2.imshow("mask2", mask2)
cv2.imshow("mask3", mask3)

result1 = cv2.bitwise_and(cats, cats, mask=mask1)
result2 = cv2.bitwise_and(cats, cats, mask=mask2)
result3 = cv2.bitwise_and(cats, cats, mask=mask3)

cv2.imshow("result1", result1)
cv2.imshow("result2", result2)
cv2.imshow("result3", result3)

cv2.waitKey(0)
cv2.destroyAllWindows()