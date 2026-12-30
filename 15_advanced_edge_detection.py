import cv2
import numpy as np

park = cv2.imread("assets/park.jpg")
cv2.imshow("Park", park)

gray = cv2.cvtColor(park, cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray", gray)

canny = cv2.Canny(gray, 150, 175)
cv2.imshow("Canny", canny)

laplacian = cv2.Laplacian(gray, cv2.CV_64F)
laplacian = np.uint8(np.absolute(laplacian))
cv2.imshow("Laplacian", laplacian)

sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0)
cv2.imshow("Sobel X", sobel_x)

sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1)
cv2.imshow("Sobel Y", sobel_y)

sobel_combined = cv2.bitwise_or(sobel_x, sobel_y)
cv2.imshow("Sobel Combined", sobel_combined)

cv2.waitKey(0)
cv2.destroyAllWindows()