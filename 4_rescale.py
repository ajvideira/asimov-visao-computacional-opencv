import cv2
import numpy as np

def rescale(frame: np.ndarray, scale: float) -> np.ndarray:
    height, width, _ = frame.shape
    new_height = int(height * scale)
    new_width = int(width * scale)
    new_frame = cv2.resize(frame, (new_width, new_height), interpolation=cv2.INTER_AREA)
    return new_frame

cat = cv2.imread("assets/cat.jpg")
cv2.imshow("Original cat", cat)
new_cat = rescale(cat, 0.5)
cv2.imshow("Rescaled cat", new_cat)
cv2.waitKey(0)