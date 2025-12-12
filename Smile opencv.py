

import cv2
face_cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
smile_cascade_path = cv2.data.haarcascades + "haarcascade_smile.xml"

face_cascade = cv2.CascadeClassifier(face_cascade_path)
smile_cascade = cv2.CascadeClassifier(smile_cascade_path)

# فتح كاميرا الويب (0 = الكاميرا الافتراضية)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: the camera cannot be opened")
    exit()

# إعدادات لتحسين الأداء/حساسية اكتشاف الابتسامة
SMILE_SCALE_FACTOR = 1.7  
SMILE_MIN_NEIGHBORS = 22  
SMILE_MIN_SIZE = (25, 25) 

while True:
    ret, frame = cap.read()
    if not ret:
        break

   
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
  
    gray = cv2.equalizeHist(gray)

    # كشف الوجوه
    faces = face_cascade.detectMultiScale(gray,
                                          scaleFactor=1.1,
                                          minNeighbors=5,
                                          minSize=(60, 60))

    for (x, y, w, h) in faces:
        # مستطيل حول الوجه
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # نركّز على منطقة الفم (أسفل منتصف الوجه) لتحسين الدقة
        roi_gray = gray[y + int(h/2): y + h, x: x + w]
        roi_color = frame[y + int(h/2): y + h, x: x + w]

        if roi_gray.size == 0:
            continue

        # كشف الابتسامة داخل ROI
        smiles = smile_cascade.detectMultiScale(roi_gray,
                                                scaleFactor=SMILE_SCALE_FACTOR,
                                                minNeighbors=SMILE_MIN_NEIGHBORS,
                                                minSize=SMILE_MIN_SIZE)

        if len(smiles) > 0:
            # لو اكتشفنا ابتسامة — نرسم نص ونسجل أول اكتشاف
            cv2.putText(frame, "Smiling :)", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
            # أرسم مستطيل حول أول ابتسامة
            (sx, sy, sw, sh) = smiles[0]
            cv2.rectangle(roi_color, (sx, sy), (sx + sw, sy + sh), (0, 255, 255), 2)
        else:
            cv2.putText(frame, "Not Smiling", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)

    cv2.imshow("Smile Detection - Press q to quit", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
