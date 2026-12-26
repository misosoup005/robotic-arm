import cv2


from arm_tracker import ArmTracker 
from tracker import Tracker
from hand_tracker import HandTracker
import time

index = 0 #default camera is indexed at 0
camera = cv2.VideoCapture(index)
armTracker = ArmTracker("./models/pose_landmarker_full.task")
handTracker = HandTracker("./models/hand_landmarker.task")


while camera.isOpened():
    success, frame= camera.read()

    if not success:
        break

    height,width,_ = frame.shape
    
    
    timestamp_ms = int(time.monotonic()*1000)

    people = armTracker.detect(frame,timestamp_ms)
    hands = handTracker.detect(frame,timestamp_ms)
     
    body = armTracker.get_arm_landmarks(people,"right") #tuple of (shoulder,elbow,wrist)
    hand = handTracker.get_hand_landmarkers(hands,"right") #tuple of (wrist, thumb,index, middle_mcp)
    for landmarks in (body,hand):
        if landmarks is None:
            cv2.putText(frame,"Get your body in Frame",(round(0.75*width),round(0.2*height)),cv2.FONT_HERSHEY_SIMPLEX,1.2,(165,0,199),1)
            continue

        points = []
        for joint in landmarks:
            x = round(joint.x * (width-1)) 
            y = round(joint.y * (height-1))
            points.append((x,y))

        for i in range(len(points)):
            cv2.circle(frame, points[i],8,(0,255,0,),-1)
            if i <len(points)-1:
                cv2.line(frame,points[i],points[i+1],(0,255,0),1)

        if landmarks is body:
            elbow_angle = armTracker.calculate_angle(body[1:],width,height)
            shoulder_angle = armTracker.calculate_angle(body[:3],width,height)
            if elbow_angle is not None:
                cv2.putText(frame,f"elbow angle:{elbow_angle:.1f} deg",points[2],cv2.FONT_HERSHEY_SIMPLEX,1.2,(0,255,0),1)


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
handTracker.close()
camera.release()
cv2.destroyAllWindows()