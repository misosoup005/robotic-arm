import cv2

index = 0 
camera1 = cv2.VideoCapture(index)

success, frame= camera1.read()

def cameraCaptureWorking(camera:cv2.VideoCapture= 1):
    return camera.isOpened()

while cameraCaptureWorking(camera1):
    success, frame= camera1.read()
    cameraCaptureWorking(camera1)
    cv2.imshow("Camera",frame)
    quitKey = ord('q')
    waitKey = cv2.waitKey(1) & 0xFF #bitwise and operation between the input and 255
    if not success or quitKey == waitKey: 
        break

camera1.release()
cv2.destroyAllWindows()