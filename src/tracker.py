import mediapipe as mp
import numpy as np
import cv2

class Tracker:
    def detect(self,frame:np.ndarray,timestamp_ms: int):
        rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb_frame)
        result = self.detector.detect_for_video(image=mp_image,timestamp_ms=timestamp_ms)

        return result

    def close(self):
        self.detector.close()

    def calculate_angle(self,landmarks:tuple,width: int,height : int):
        point_a,point_b,point_c = landmarks

        vectorA = ((point_a.x-point_b.x)*width,(point_a.y-point_b.y)* height) #vector ab
        vectorB = ((point_c.x - point_b.x)*width,(point_c.y - point_b.y)*height) #vector bc
        
        mod_a = np.linalg.norm(vectorA)
        mod_b = np.linalg.norm(vectorB)

        if mod_a == 0 or mod_b == 0 :
            return 
        
        cos_delta = (np.dot(vectorA,vectorB)/(mod_a*mod_b)) #dot product with cos
        cos_delta = np.clip(cos_delta ,-1,1) 
        delta = np.degrees(np.arccos(cos_delta))

        return delta
    