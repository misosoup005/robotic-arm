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

    height,width,_ = frame.shape
    
    
    timestamp_ms = int(time.monotonic()*1000)

    people = armTracker.detect(frame,timestamp_ms)
    arm = armTracker.get_arm_landmarks(people,"right") #tuple of (shoulder,elbow,wrist)
    if arm is not None:
        shoulder,elbow,wrist = arm
        points = []
        for joint in arm:
            points.append((round(joint.x*(width-1)),round(joint.y*(height-1))))

        for i in points:
            x,y = i
            
            cv2.circle(frame,(x,y),8,(0,255,0),-1)
            cv2.line(frame,points[0],points[1],(0,255,0),1)
            cv2.line(frame,points[1],points[2],(0,255,0),1)

        elbow_angle = armTracker.calculate_angle(arm)
        
    cv2.imshow("Camera",frame)
    quitKey = ord('q') #get unicode
    waitKey = cv2.waitKey(1) & 0xFF #bitwise and operation between the input and 255

        # print(f"x:{wrist.x:.4f}|y:{wrist.y:.4f}|z:{wrist.z:.4f}",end="\r")
        # print(f"x:{wrist_x:.4f}|y:{wrist_y:.4f}")
        # print(f"shoulder:{shoulder.visibility:.4f}|elbow:{elbow.visibility:.4f}|wrist:{wrist.visibility:.4f}",end="\r")


    #force quit
    if quitKey == waitKey: 
        break



armTracker.close()
camera.release()
cv2.destroyAllWindows()