import cv2
import numpy as np

def translate(img: np.ndarray, x: int, y: int) -> np.ndarray:
    translation_matrix = np.float32([[1, 0, x], [0, 1, y]])
    dimensions = (img.shape[1], img.shape[0])

    return cv2.warpAffine(img, translation_matrix, dimensions)

def rotate(
        img: np.ndarray, angle: float,
        rotation_point: tuple[float, float] | None = None,
        scale: float = 1.0) -> np.ndarray:
    height, width = img.shape[:2]
    dimensions = (width, height)

    if rotation_point is None:
        rotation_point = (width-1 / 2, height-1 / 2)

    matrix = cv2.getRotationMatrix2D(rotation_point, angle, scale)

    return cv2.warpAffine(img, matrix, dimensions)

park = cv2.imread("assets/park.jpg")
cv2.imshow("Park", park)

img_translated = translate(park, 50, 50)
cv2.imshow("Park Translated", img_translated)

img_rotated = rotate(park, 45)
cv2.imshow("Park Rotated", img_rotated)

img_fliped_horizontal = cv2.flip(park, 1)
cv2.imshow("Park Flipped Horizontal", img_fliped_horizontal)

img_fliped_vertical = cv2.flip(park, 0)
cv2.imshow("Park Flipped Vertical", img_fliped_vertical)

img_fliped_diagonal = cv2.flip(park, -1)
cv2.imshow("Park Flipped Diagonal", img_fliped_diagonal)

img_resized = cv2.resize(park, (500, 500), interpolation=cv2.INTER_CUBIC)
cv2.imshow("Park Resized", img_resized)

img_cropped = park[200:400, 200:400]
cv2.imshow("Park Cropped", img_cropped)

cv2.waitKey(0)