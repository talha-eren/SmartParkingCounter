# PARK COUNTER – TÜRKÇE
import cv2
import pickle
import numpy as np

width = 27
height = 15

cap = cv2.VideoCapture("video.mp4")

with open("CarParkPos", "rb") as f:
    posList = pickle.load(f)


def checkParkSpace(imgDilate, img):
    spaceCounter = 0
    overlay = img.copy()

    for i, pos in enumerate(posList):
        x, y = pos
        img_crop = imgDilate[y:y + height, x:x + width]
        count = cv2.countNonZero(img_crop)

        if count < 150:
            color = (0, 255, 0)
            spaceCounter += 1
            cv2.rectangle(overlay, pos, (x + width, y + height), color, -1)
        else:
            color = (0, 0, 255)

        cv2.rectangle(img, pos, (x + width, y + height), color, 1)
        cv2.putText(img, str(i + 1), (x, y - 3),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, color, 1)

    # Transparan overlay
    img[:] = cv2.addWeighted(overlay, 0.25, img, 0.75, 0)

    h, w = img.shape[:2]

    # Üst: Boş yer sayısı
    bar_height_top = 32
    cv2.rectangle(img, (0, 0), (w, bar_height_top), (0, 0, 0), -1)
    cv2.putText(img, f"BOS YER: {spaceCounter}/{len(posList)}",
                (10, 23),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                (0, 255, 255), 2)

    # Alt: Doluluk yüzdesi
    percent = int((spaceCounter / len(posList)) * 100)
    bar_height_bottom = 32
    cv2.rectangle(img, (0, h - bar_height_bottom), (w, h), (0, 0, 0), -1)

    text = f"DOLULUK: %{percent}"
    (text_width, _), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
    x_text = int((w - text_width) / 2)
    y_text = h - 8
    cv2.putText(img, text, (x_text, y_text), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)


# Ana döngü
while True:
    success, img = cap.read()
    if not success:
        break

    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    imgBlur = cv2.GaussianBlur(imgGray, (3, 3), 1)
    imgThreshold = cv2.adaptiveThreshold(
        imgBlur, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        25, 16
    )
    imgMedian = cv2.medianBlur(imgThreshold, 5)
    imgDilate = cv2.dilate(imgMedian, np.ones((3, 3)), iterations=1)

    checkParkSpace(imgDilate, img)

    cv2.imshow("PARK COUNTER", img)
    if cv2.waitKey(150) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
