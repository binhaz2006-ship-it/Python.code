import cv2
import numpy as np

# Load Haar cascade cho mặt và miệng
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
mouth_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_smile.xml")

# Đọc ảnh
img = cv2.imread("E:/Binh.code/LHP.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(gray, 1.3, 5)

for (x, y, w, h) in faces:
    face_roi = img[y:y+h, x:x+w]

    # --- Làm trắng da mạnh ---
    hsv = cv2.cvtColor(face_roi, cv2.COLOR_BGR2HSV)
    h_, s_, v_ = cv2.split(hsv)
    s_ = cv2.subtract(s_, 60)   # giảm saturation nhiều hơn
    v_ = cv2.add(v_, 60)        # tăng sáng mạnh hơn
    face_roi = cv2.cvtColor(cv2.merge([h_, s_, v_]), cv2.COLOR_HSV2BGR)

    img[y:y+h, x:x+w] = face_roi

    # --- Làm đỏ môi ---
    mouths = mouth_cascade.detectMultiScale(gray[y:y+h, x:x+w], 1.7, 11)
    for (mx, my, mw, mh) in mouths:
        lip_roi = img[y+my:y+my+mh, x+mx:x+mx+mw]
        hsv = cv2.cvtColor(lip_roi, cv2.COLOR_BGR2HSV)
        h_, s_, v_ = cv2.split(hsv)
        s_ = cv2.add(s_, 80)  # môi đỏ rõ hơn
        v_ = cv2.add(v_, 40)  # sáng hơn
        lip_roi = cv2.cvtColor(cv2.merge([h_, s_, v_]), cv2.COLOR_HSV2BGR)
        img[y+my:y+my+mh, x+mx:x+mx+mw] = lip_roi
        break

cv2.imwrite("result.jpg", img)
print("Ảnh đã chỉnh -> result.jpg (da trắng rõ, môi đỏ rõ)")
