'''import cv2
import numpy as np

def detect_color(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        pixel = frame[y, x]
        b, g, r = int(pixel[0]), int(pixel[1]), int(pixel[2])
        print(f"RGB: ({r}, {g}, {b}) at position ({x}, {y})")

cap = cv2.VideoCapture(0)
cv2.namedWindow("Color Detector")
cv2.setMouseCallback("Color Detector", detect_color)

frame = None

while True:
    ret, frame = cap.read()
    cv2.imshow("Color Detector", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()'''  #rgb values printing on mouse click in video feed

import cv2
import numpy as np

def get_color_name(r, g, b):
    colors = {
        "Red": (255, 0, 0),
        "Green": (0, 128, 0),
        "Blue": (0, 0, 255),
        "Yellow": (255, 255, 0),
        "Orange": (255, 165, 0),
        "Purple": (128, 0, 128),
        "Pink": (255, 192, 203),
        "White": (255, 255, 255),
        "Black": (0, 0, 0),
        "Gray": (128, 128, 128),
        "Brown": (139, 69, 19),
        "Cyan": (0, 255, 255),
        "Magenta": (255, 0, 255),
        "Lime": (0, 255, 0),
        "Indigo": (75, 0, 130),
        "Violet": (238, 130, 238),
        "Gold": (255, 215, 0),
        "Silver": (192, 192, 192),
        "Beige": (245, 245, 220),
        "Maroon": (128, 0, 0),
        "Navy": (0, 0, 128),
        "Teal": (0, 128, 128),
        "Coral": (255, 127, 80),
        "Salmon": (250, 128, 114),
        "Khaki": (240, 230, 140),
        "Turquoise": (64, 224, 208),
        "Lavender": (230, 230, 250),
        "Peach": (255, 218, 185),
    }
    
    min_dist = float('inf')
    closest_color = "Unknown"
    
    for name, (cr, cg, cb) in colors.items():
        dist = ((r - cr)**2 + (g - cg)**2 + (b - cb)**2) ** 0.5
        if dist < min_dist:
            min_dist = dist
            closest_color = name
    
    return closest_color

def detect_color(event, x, y, flags, param):
    global clicked_color, clicked_rgb
    if event == cv2.EVENT_LBUTTONDOWN:
        pixel = frame[y, x]
        b, g, r = int(pixel[0]), int(pixel[1]), int(pixel[2])
        clicked_color = get_color_name(r, g, b)
        clicked_rgb = f"RGB: ({r},{g},{b})"
clicked_color = ""
clicked_rgb = ""
frame = None

cap = cv2.VideoCapture(0)
cv2.namedWindow("Color Detector")
cv2.setMouseCallback("Color Detector", detect_color)

while True:
    ret, frame = cap.read()
    if clicked_color:
        cv2.putText(frame, clicked_color, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
        cv2.putText(frame, clicked_rgb, (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Color Detector", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()