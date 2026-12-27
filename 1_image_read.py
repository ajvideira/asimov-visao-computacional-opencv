import cv2

img = cv2.imread('assets/cat.jpg')
img_large = cv2.imread('assets/cat_large.jpg')

cv2.imshow("Little Cat", img)
cv2.imshow("Large Cat", img_large)

cv2.waitKey(0)
cv2.destroyAllWindows()

