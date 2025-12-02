import cv2
import numpy as np

img = cv2.imread('strus.bmp')
img2= cv2.imread('strus.bmp')
img3= cv2.imread('strus.bmp')


cv2.imshow("oryginal", img)

for i in range(512):
    for j in range(512):
        for v in range(3):
            img2[i][j][v]= 0
            img3[i][j][v]= 0
for i in range(512 -1):
    for j in range(512 -1):
        #green w kupie
        if i%3 == 1:
            if j%3 == 1:
                img2[i][j][1] = img[i][j][1]
                img2[i][j+1][1] = img[i][j+1][1]

                img2[i+1][j][1] = img[i][j][1]
                img2[i+1][j+1][1] = img[i][j][1]


           #green co 3
        if i %3 == 0:
            if j %3 == 0:
                img2[i][j][1]= img[i][j][1]
                #print(i,j)
        #blue 0
        if i%6 == 0:
            if j%12 == 1:
                img2[i][j][0] = img[i][j][0]
            if j%12 == 5:
                img2[i][j][0] = img[i][j][0]
            if j%12 == 7:
                img2[i][j][0] = img[i][j][0]
            if j%12 == 11:
                img2[i][j][0] = img[i][j][0]
        if i%6 == 1:
            if j % 12 == 3:
                img2[i][j][0] = img[i][j][0]
            if j % 12 == 9:
                img2[i][j][0] = img[i][j][0]
        if i%6 == 2:
            if j%12 == 0:
                img2[i][j][0] = img[i][j][0]
            if j%12 == 6:
                img2[i][j][0] = img[i][j][0]
        if i%6 == 3:
            if j%12 == 2:
                img2[i][j][0] = img[i][j][0]
            if j%12 == 4:
                img2[i][j][0] = img[i][j][0]
            if j%12 == 8:
                img2[i][j][0] = img[i][j][0]
            if j%12 == 10:
                img2[i][j][0] = img[i][j][0]
        if i % 6 == 4:
            if j % 12 == 0:
                img2[i][j][0] = img[i][j][0]
            if j % 12 == 6:
                img2[i][j][0] = img[i][j][0]
        if i % 6 == 5:
            if j % 12 == 3:
                img2[i][j][0] = img[i][j][0]
            if j % 12 == 9:
                img2[i][j][0] = img[i][j][0]

  #red
        if i % 6 == 0:
            if j % 12 == 2:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 4:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 8:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 10:
                img2[i][j][2] = img[i][j][2]
        if i % 6 == 1:
            if j % 12 == 0:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 6:
                img2[i][j][2] = img[i][j][2]
        if i % 6 == 2:
            if j % 12 == 3:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 9:
                img2[i][j][2] = img[i][j][2]
        if i % 6 == 3:
            if j % 12 == 1:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 5:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 7:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 11:
                img2[i][j][2] = img[i][j][2]
        if i % 6 == 4:
            if j % 12 == 3:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 9:
                img2[i][j][2] = img[i][j][2]
        if i % 6 == 5:
            if j % 12 == 0:
                img2[i][j][2] = img[i][j][2]
            if j % 12 == 6:
                img2[i][j][2] = img[i][j][2]





cv2.imshow("xtrans", img2)
#cv2.imshow("diff", img3)
cv2.waitKey(0)
cv2.destroyAllwindows()