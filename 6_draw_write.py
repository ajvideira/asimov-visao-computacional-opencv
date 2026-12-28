from curses.textpad import rectangle

import cv2
import numpy as np

blank_img = np.full((500,500,3), 255, dtype=np.uint8)

cv2.imshow("blank image", blank_img)

blue = 255,0,0
green = 0,255,0
red = 0,0,255
yellow = 0,255,255

red_img = blank_img.copy()
red_img[:] = red
cv2.imshow("red image", red_img)

circle = blank_img.copy()
cv2.circle(circle, (250,250), 50, red, 10)
cv2.circle(circle, (250,250), 40, blue, 10)
cv2.circle(circle, (250,250), 30, green, 10)
cv2.imshow("circle", circle)

#rectangle = blank_img.copy()
#cv2.rectangle(rectangle, (0, 0), (249, 249), red, -1)
#cv2.rectangle(rectangle, (250, 0), (499, 249), blue, -1)
#cv2.rectangle(rectangle, (0, 250), (249, 499), green, -1)
#cv2.rectangle(rectangle, (250, 250), (499, 499), yellow, -1)

#versão otimizada
height, width = blank_img.shape[:2]
mid_width = width // 2
mid_height = height // 2

rectangle = blank_img.copy()
cv2.rectangle(rectangle, (0, 0), (mid_width-1, mid_height-1), red, -1)
cv2.rectangle(rectangle, (mid_width, 0), (width-1, mid_height-1), blue, -1)
cv2.rectangle(rectangle, (0, mid_height), (mid_width-1, height-1), green, -1)
cv2.rectangle(rectangle, (mid_width, mid_height), (width-1, height-1), yellow, -1)

cv2.imshow("rectangle", rectangle)

line = blank_img.copy()
line = cv2.line(line, (0,0), (width-1,height-1), red, 10)
line = cv2.line(line, (0,height-1), (width-1, 0), red, 10)
cv2.imshow("line", line)

text = "Asimov Academy"
font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 1
thickness = 5

(text_width, text_height), _ = cv2.getTextSize(text, font, font_scale, thickness)

x_text = (width - text_width) // 2
y_text = (height - text_height) // 2

write = blank_img.copy()
cv2.putText(write, text, (x_text, y_text), font, font_scale, red, thickness)
cv2.imshow("write", write)

cv2.waitKey(0)