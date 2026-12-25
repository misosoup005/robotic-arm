import cv2
import numpy as np
from tracker import Tracker
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

class ArmTracker(Tracker):
    def __init__(self,modelPath:str):
        self.base_options = python.BaseOptions(model_asset_path=modelPath)
        self.options = vision.PoseLandmarkerOptions(base_options=self.base_options,running_mode=vision.RunningMode.VIDEO, num_poses=1)
        self.detector = vision.PoseLandmarker.create_from_options(self.options)
        

    

    def get_arm_landmarks(self,result,side:str):
        
        if result.pose_landmarks == []:
            return 

        person = result.pose_landmarks[0]
        if side.upper() == "LEFT":
            hip = person[23]
            shoulder = person[11]
            elbow = person[13]
            wrist = person[15]

        elif side.upper() =="RIGHT":
            hip = person[24]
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


        return (hip,shoulder,elbow,wrist)

    
    



    def close(self):
        self.detector.close()