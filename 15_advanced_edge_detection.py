import cv2
import numpy as np

park = cv2.imread("assets/park.jpg")
cv2.imshow("Park", park)

gray = cv2.cvtColor(park, cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray", gray)

blurred = cv2.GaussianBlur(gray, (5, 5), 0)
cv2.imshow("Blurred", blurred)

canny = cv2.Canny(blurred, 150, 175)
cv2.imshow("Canny", canny)

laplacian = cv2.Laplacian(blurred, cv2.CV_64F)
laplacian_convert_scale_abs = cv2.convertScaleAbs(laplacian)
cv2.imshow("Laplacian convert scale abs", laplacian_convert_scale_abs)

sobel_x = cv2.Sobel(blurred, cv2.CV_64F, 1, 0)
sobel_y = cv2.Sobel(blurred, cv2.CV_64F, 0, 1)
sobel_combined_bitwise = cv2.bitwise_or(sobel_x, sobel_y)
sobel_combined_magnitude = cv2.magnitude(sobel_x, sobel_y)

sobel_x = cv2.convertScaleAbs(sobel_x)
sobel_y = cv2.convertScaleAbs(sobel_y)
sobel_combined_bitwise = cv2.convertScaleAbs(sobel_combined_bitwise)
sobel_combined_magnitude = cv2.convertScaleAbs(sobel_combined_magnitude)

cv2.imshow("Sobel Y", sobel_y)
cv2.imshow("Sobel X", sobel_x)
cv2.imshow("Sobel Combined Bitwise", sobel_combined_bitwise)
cv2.imshow("Sobel Combined Magnitude", sobel_combined_magnitude)

cv2.waitKey(0)
cv2.destroyAllWindows()