import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

#Preprocessing
    # resizing and flipping the frame
    frame = cv2.resize(frame, (640, 480))
    frame = cv2.flip(frame, 1)
    # REGION OF INTEREST
    roi = frame[100:400, 100:400]

    #Convert to HSV- to detect skin color (might replace with mal's library)
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    # Define skin color range
    lower_skin = (0, 48, 40)
    upper_skin = (20, 255, 255)

    # Create mask&perform morphological operations
    mask = cv2.inRange(hsv, lower_skin, upper_skin)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    mask =cv2.GaussianBlur(mask,(5,5),0)
    mask = cv2.erode(mask, kernel, iterations=2)
    mask = cv2.dilate(mask, kernel, iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)


    # Show results
    cv2.imshow("Frame", frame)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()