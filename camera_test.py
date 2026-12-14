import cv2  # OpenCV: lets Python use your webcam

cam = cv2.VideoCapture(0)  # open camera #0 (your built-in webcam)

while True:                         # repeat forever, once per video frame
    ok, frame = cam.read()          # grab one picture from the camera
    frame = cv2.flip(frame, 1)      # mirror it, like a selfie camera
    cv2.imshow("Camera test", frame)  # show it in a window
    if cv2.waitKey(1) == ord("q") or cv2.getWindowProperty("Camera test", cv2.WND_PROP_VISIBLE) < 1:
        break

cam.release()            # let go of the camera
cv2.destroyAllWindows()  # close the window