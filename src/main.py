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

    people = armTracker.detect(frame,timestamp_ms)
    arm = armTracker.get_arm_landmarks(people,"right") #tuple of (shoulder,elbow,wrist)
    if arm is not None:
        shoulder,elbow,wrist = arm

        print(f"x:{wrist.x:.4f}|y:{wrist.y:.4f}|z:{wrist.z:.4f}",end="\r")
        print(f"shoulder:{shoulder.visibility:.4f}|elbow:{elbow.visibility:.4f}|wrist:{wrist.visibility:.4f}",end="\r")



    #force quit
    if quitKey == waitKey: 
        break



armTracker.close()
camera.release()
cv2.destroyAllWindows()