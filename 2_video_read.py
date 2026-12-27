import cv2

cap = cv2.VideoCapture("assets/dog.mp4")

while True:
    ok, frame = cap.read()
    if not ok:
        break

    cv2.imshow("Dog", frame)

    if cv2.waitKey(33) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
