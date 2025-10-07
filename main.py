import cv2 as cv
import numpy as np


def nothing(x):
    pass

webcam = cv.VideoCapture(0)

cv.namedWindow('Tracking')

cv.createTrackbar('Lower Hue', 'Tracking', 0, 255, nothing)
cv.createTrackbar('Lower Saturation', 'Tracking', 0, 255, nothing)
cv.createTrackbar('Lower Value', 'Tracking', 0, 255, nothing)
cv.createTrackbar('Higher Hue', 'Tracking', 0, 255, nothing)
cv.createTrackbar('Higher Saturation', 'Tracking', 0, 255, nothing)
cv.createTrackbar('Higher Value', 'Tracking', 0, 255, nothing)

while True:
    bool, frame = webcam.read()
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

    lower_hue = cv.getTrackbarPos('Lower Hue', 'Tracking')
    lower_sat = cv.getTrackbarPos('Lower Saturation', 'Tracking')
    lower_value = cv.getTrackbarPos('Lower Value', 'Tracking')
    higher_hue = cv.getTrackbarPos('Higher Hue', 'Tracking')
    higher_sat = cv.getTrackbarPos('Higher Saturation', 'Tracking')
    higher_value = cv.getTrackbarPos('Higher Value', 'Tracking')


    lower_boundary = np.array([lower_hue, lower_sat, lower_value])
    upper_boundary = np.array([higher_hue, higher_sat, higher_value])

    mask = cv.inRange(hsv, lower_boundary, upper_boundary)
    res = cv.bitwise_and(frame, frame, mask = mask)

    cv.imshow('Frame', frame)
    cv.imshow('Mask', mask)
    cv.imshow("res", res)

    if cv.waitKey(25) & 0xFF == ord('q'):
        break

webcam.release()
cv.destroyAllWindows()