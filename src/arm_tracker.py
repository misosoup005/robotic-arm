import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

class ArmTracker:
    def __init__(self,modelPath:str):
        self.base_options = python.BaseOptions(model_asset_path=modelPath)
        self.options = vision.PoseLandmarkerOptions(base_options=self.base_options,running_mode=vision.RunningMode.VIDEO, num_poses=1)
        self.detector = vision.PoseLandmarker.create_from_options(self.options)
        

    def detect(self,frame:np.ndarray,timestamp_ms: int):
        rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb_frame)
        result = self.detector.detect_for_video(image=mp_image,timestamp_ms=timestamp_ms)

        return result


    def get_arm_landmarks(self,result,side:str):
        
        if result.pose_landmarks == []:
            return 

        person = result.pose_landmarks[0]
        if side.upper() == "LEFT":
            shoulder = person[11]
            elbow = person[13]
            wrist = person[15]

        elif side.upper() =="RIGHT":
            shoulder = person[12]
            elbow = person[14]
            wrist = person[16]
        else:
            raise ValueError
        
        visibillity_threshold = 0.7
        min_visibility = min(shoulder.visibility,elbow.visibility,wrist.visibility)
        if min_visibility < visibillity_threshold:
            return

        for joint in (shoulder,elbow,wrist):
            if  not(joint.x >=0 and joint.x<=1 and joint.y >=0 and joint.y<=1):
                return


        return (shoulder,elbow,wrist)

    def calculate_angle(self,arm:tuple):
        shoulder,elbow,wrist = arm

        a = (shoulder.x-elbow.x,shoulder.y-elbow.y)
        b = (wrist.x - elbow.x,wrist.y - elbow.y)
        mod_a = np.linalg.norm(a)
        mod_b = np.linalg.norm(b)
        if mod_a == 0 or mod_b == 0 :
            return 
        delta = np.degrees(np.arccos(np.dot(a,b)/(mod_a*mod_b))) #dot product and convert to degrees from rad
        delta = np.clip(delta,-1,1) 
        return delta


    def close(self):
        self.detector.close()