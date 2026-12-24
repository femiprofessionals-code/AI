# take the brand name off the toy in the chair photo
import cv2,numpy as np
f='raw/ph/68507acd90822de8.jpg';m=cv2.imread(f);k=np.zeros(m.shape[:2],np.uint8);k[583+27:583+39,136+55:136+83]=255
cv2.imwrite('raw/ph/chair.png',cv2.inpaint(m,k,4,cv2.INPAINT_TELEA))
