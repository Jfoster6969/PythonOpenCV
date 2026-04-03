import cv2
import os

success = True


def get_Path():
    path = input("Enter the path: ")
    outputPath = input("Enter the output path: ")
    if not os.path.exists(outputPath):
        os.makedirs(outputPath)
    return path, outputPath

def capture_Frames(path, outputPath):
    cap = cv2.VideoCapture(path)
    framCounter = 0
    while True:
        success, frame = cap.read()

        if not success:
            break


        framCounter += 1
        fileName = f"frame{framCounter}.jpg"
        fullPath = os.path.join(outputPath, fileName)
        cv2.imwrite(fullPath, frame)
path, outputPath = get_Path()
capture_Frames(path, outputPath)








