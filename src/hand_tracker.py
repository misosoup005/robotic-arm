import cv2
import numpy as np
from tracker import Tracker
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
class HandTracker(Tracker):
    def __init__(self,modelPath:str):
        self.base_options = python.BaseOptions(model_asset_path= modelPath)
        self.options = vision.HandLandmarkerOptions(base_options = self.base_options,running_mode = vision.RunningMode.VIDEO,num_hands = 1)
        self.detector = vision.HandLandmarker.create_from_options(self.options)

    
    def get_hand_landmarkers(self,result,side:str):
        if result is None or not result.hand_landmarks:
            return

        hand = result.hand_landmarks[0]
        wrist= hand[0]
        thumb = hand[4]
        index = hand[8]
        middle_mcp = hand[9]
        for joint in (wrist,thumb,index,middle_mcp):
            if not (0<=joint.x<= 1 and 0<= joint.y<=1):
                return 

        return (wrist,thumb,index,middle_mcp)


    def calculate_grip_ratio(self, landmark:tuple, width: int, height:int):
        wrist,thumb,index,middle_mcp = landmark

        finger_distance = np.linalg.norm(((thumb.x - index.x )*width),(thumb.y - index.y)*width)
        palm_distance = np.linalg.norm((wrist.x - middle_mcp.x)*width,(wrist.y - middle_mcp.y)*height)
        if palm_distance == 0 :
            return 
        
        grip = finger_distance/palm_distance
        return grip





    
