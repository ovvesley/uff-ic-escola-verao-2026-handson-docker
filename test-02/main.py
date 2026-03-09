import cv2
import numpy as np

img = np.zeros((200, 400, 3), dtype=np.uint8)

cv2.putText(img, "Docker!", (50,120),
            cv2.FONT_HERSHEY_SIMPLEX,
            2, (255,255,255), 3)

cv2.imwrite("output.png", img)

print("Imagem criada")