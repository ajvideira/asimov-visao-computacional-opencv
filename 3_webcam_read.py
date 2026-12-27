from cv2_enumerate_cameras import enumerate_cameras
import cv2

for camera in enumerate_cameras():
    print(camera)

cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()