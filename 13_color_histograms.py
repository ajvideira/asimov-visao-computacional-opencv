import cv2
import numpy as np
import matplotlib.pyplot as plt

cats = cv2.imread('assets/cats.jpg')
cv2.imshow("cats", cats)

gray = cv2.cvtColor(cats, cv2.COLOR_BGR2GRAY)
cv2.imshow("gray", gray)

gray_hist = cv2.calcHist([gray], [0], None, [256], [0, 256])

plt.figure()
plt.title("Histograma de escala de cinza, sem máscara")
plt.xlabel("Intervalos/Setores")
plt.ylabel("Número de pixels")
plt.plot(gray_hist)
plt.xlim([0, 256])
plt.show()

plt.figure()
plt.title("Histograma de BGR, sem máscara")
plt.xlabel("Intervalos/Setores")
plt.ylabel("Número de pixels")

colors = ['b', 'g', 'r']

for channel, color in enumerate(colors):
    hist = cv2.calcHist([cats], [channel], None, [256], [0, 256])
    plt.plot(hist, color=color)
    plt.xlim([0, 256])

plt.show()

cv2.waitKey(0)
cv2.destroyAllWindows()