import cv2

img = cv2.imread("assets/cat.jpg")
cv2.imshow("Imaget", img)

# 1. Convert BGR to Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray Image", gray)

# 2. Blur - Borrar imagem
blurred = cv2.GaussianBlur(gray, (3, 3), cv2.BORDER_DEFAULT)
cv2.imshow("Blurred", blurred)

# 3. Edge Cascade - Detecção de borda
canny = cv2.Canny(gray, 250, 200)
cv2.imshow("Canny", canny)
canny_blurred = cv2.Canny(blurred, 250, 200)
cv2.imshow("Canny_blurred", canny_blurred)

# 4. Dilating Image - Dilatar Imagem
dilated = cv2.dilate(canny_blurred, (9,9), iterations=3)
cv2.imshow("Dilated", dilated)

# 5. Eroding Image - Corroer imagem
eroded = cv2.erode(dilated, (9,9), iterations=3)
cv2.imshow("Eroded", eroded)

# 6 Resing Image
resized = cv2.resize(img, (200,200))
cv2.imshow("Resized", resized)

cv2.waitKey(0)