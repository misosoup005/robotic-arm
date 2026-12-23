import cv2

from arm_tracker import ArmTracker 
import time

index = 0 #default camera is indexed at 0
camera = cv2.VideoCapture(index)
armTracker = ArmTracker("./models/pose_landmarker_full.task")


while camera.isOpened():
    success, frame= camera.read()

    if not success:
        break

    cv2.imshow("Camera",frame)
    quitKey = ord('q') #get unicode
    waitKey = cv2.waitKey(1) & 0xFF #bitwise and operation between the input and 255
    timestamp_ms = int(time.monotonic()*1000)
    landmarks = armTracker.detect(frame,timestamp_ms).pose_landmarks

    if quitKey == waitKey: 
        break
    print(len(landmarks))


armTracker.close()
camera.release()
cv2.destroyAllWindows()