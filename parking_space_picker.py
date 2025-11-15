# PARK SPACE PICKER – FULL VERSION
import cv2
import pickle

posList = []
width = 27
height = 15

# Daha önce kayıt varsa yükle
try:
    with open("CarParkPos", "rb") as f:
        posList = pickle.load(f)
except:
    posList = []


def mouseClick(events, x, y, flags, params):
    if events == cv2.EVENT_LBUTTONDOWN:
        posList.append((x, y))

    if events == cv2.EVENT_RBUTTONDOWN:
        for i, pos in enumerate(posList):
            x1, y1 = pos
            if x1 < x < x1 + width and y1 < y < y1 + height:
                posList.pop(i)
                break

    with open("CarParkPos", "wb") as f:
        pickle.dump(posList, f)


while True:
    img = cv2.imread("first_frame.png")

    for pos in posList:
        cv2.rectangle(img, pos, (pos[0] + width, pos[1] + height), (255, 0, 0), 2)

    cv2.imshow("PARK PICKER", img)
    cv2.setMouseCallback("PARK PICKER", mouseClick)
    cv2.waitKey(1)
