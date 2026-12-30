import cv2
import numpy as np

cat = cv2.imread("assets/cat.jpg")
cv2.imshow("Original cat", cat)

blur = cv2.blur(cat, (5, 5), 5)
cv2.imshow("Blur", blur)

gaussian_blur = cv2.GaussianBlur(cat, (5, 5), 5)
cv2.imshow("Gaussian blur", gaussian_blur)

median_blur = cv2.medianBlur(cat, 5)
cv2.imshow("Median blur", median_blur)

noisy = cv2.imread("assets/noisy_image.jpg")
cv2.imshow("Noisy image", noisy)

bilateral_filter = cv2.bilateralFilter(noisy, 15, 75, 75)
cv2.imshow("Bilateral filter", bilateral_filter)

cv2.waitKey(0)
cv2.destroyAllWindows()