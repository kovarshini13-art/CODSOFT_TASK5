import cv2
# load pre-trained face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
camera = cv2.VideoCapture(0)# start webcam
while True:
    success, frame = camera.read()
    if not success:
        print("Failed to access camera")
        break
    # convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # detect faces
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)    
    for (x, y, w, h) in faces:# draw rectangles around faces
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        cv2.putText(frame, "Face", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)    
    cv2.putText(frame, f"Faces: {len(faces)}", (10, 30),# show number of faces
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.imshow("Face Detection", frame)# display window
    if cv2.waitKey(1) == 27:# press ESC to exit
        break
camera.release() # release camera and close window
cv2.destroyAllWindows()