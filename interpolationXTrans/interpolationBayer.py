import numpy as np
import time
import cv2

path = '/Users/juliaszymanska/PycharmProjects/Pomniejszanie/interpolationXTrans/strus.bmp'


img = cv2.imread(path)
#img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
size = img.shape
bayer = cv2.imread(path)
xtrans = cv2.imread(path)
x = 0
y = 0
print(size[0],size[1])
cv2.imshow("Input", img)
cv2.waitKey(0)

#Bayer filter
#mosaicking
print(bayer[x][y])
for w in range (0, size[0]):
    for k in range (0, size[1]):
        if (w%2 == 1 and k%2== 0):
            bayer[w][k] = [bayer[w][k][0], 0, 0]        #blue
        elif (w%2==0 and k%2==1):
            bayer[w][k] = [0, 0, bayer[w][k][2]]        #red
        else:
            bayer[w][k] = [0, bayer[w][k][1], 0]        #green

cv2.imshow("Bayer", bayer)
cv2.waitKey(0)

#nearest neighbour interpolation
for w in range (0, size[0]-1):
    for k in range(0, size[1]-1):
        if (w%2==0 and k%2==0) or (w%2==1 and k%2==1):
            s = ((bayer[w][k])/2) + ((bayer[w][k+1])) + ((bayer[w+1][k])) + ((bayer[w+1][k+1])/2)           #when we on green pixel
        else:
            s = ((bayer[w][k])) + ((bayer[w][k + 1])/2) + ((bayer[w + 1][k])/2) + ((bayer[w + 1][k + 1]))   #when we on red or blue pixel
        bayer[w][k] = [s[0], s[1], s[2]]
        s=[0, 0, 0]

for w in range (0, size[0]):
    for k in range((size[1]-1), size[1]):
       bayer[w][k] = img[w][k]
for w in range (size[0]-1, size[0]):
    bayer[w] = img[w]

#X-trans filtr
#mosaicking

for w in range (0, size[0]):
    for k in range (0, size[1]):
        if (w%6 == 0 and k%6== 1) or (w%6 == 0 and k%6== 5) or (w%6 == 1 and k%6== 3) or (w%6 == 2 and k%6== 0) or (w%6 == 3 and k%6== 2) or (w%6 == 3 and k%6== 4) or (w%6 == 4 and k%6== 0) or (w%6 == 5 and k%6== 3):
            xtrans[w][k] = [xtrans[w][k][0], 0, 0]      #blue
        elif (w%6 == 0 and k%6== 2) or (w%6 == 0 and k%6== 4) or (w%6 == 1 and k%6== 0) or (w%6 == 2 and k%6== 3) or (w%6 == 3 and k%6== 1) or (w%6 == 3 and k%6== 5) or (w%6 == 4 and k%6== 3) or (w%6 == 5 and k%6== 0):
            xtrans[w][k] = [0, 0, xtrans[w][k][2]]      #red
        else:
            xtrans[w][k] = [0, xtrans[w][k][1], 0]      #green

cv2.imshow("Xtrans ", xtrans)
cv2.waitKey(0)

#nearest neighbour interpolation
for w in range (0, size[0]-5):
    for k in range(0, size[1]-5):
        if (w%3==0 and k%3==0):
            s = ((xtrans[w][k])/20) + ((xtrans[w][k + 1])/8) + ((xtrans[w][k + 2])/8) + ((xtrans[w][k + 3])/20) + ((xtrans[w][k + 4])/8) + ((xtrans[w][k + 5])/8)\
              + ((xtrans[w + 1][k])/8) + ((xtrans[w + 1][k + 1])/20) + ((xtrans[w + 1][k + 2])/20) + ((xtrans[w + 1][k + 3])/8) + ((xtrans[w + 1][k + 4])/20) + ((xtrans[w + 1][k + 5])/20) \
              + ((xtrans[w + 2][k])/8) + ((xtrans[w + 2][k + 1])/20) + ((xtrans[w + 2][k + 2])/20) + ((xtrans[w + 2][k + 3])/8) + ((xtrans[w + 2][k + 4])/20) + ((xtrans[w + 2][k + 5])/20) \
              + ((xtrans[w + 3][k])/20) + ((xtrans[w + 3][k + 1])/8) + ((xtrans[w + 3][k + 2])/8) + ((xtrans[w + 3][k + 3])/20) + ((xtrans[w + 3][k + 4])/8) + ((xtrans[w + 3][k + 5])/8) \
              + ((xtrans[w + 4][k])/8) + ((xtrans[w + 4][k + 1])/20) + ((xtrans[w + 4][k + 2])/20) + ((xtrans[w + 4][k + 3])/8) + ((xtrans[w + 4][k + 4])/20) + ((xtrans[w + 4][k + 5])/20) \
              + ((xtrans[w + 5][k])/8) + ((xtrans[w + 5][k + 1])/20) + ((xtrans[w + 5][k + 2])/20) + ((xtrans[w + 5][k + 3])/8) + ((xtrans[w + 5][k + 4])/20) + ((xtrans[w + 5][k + 5])/20)
        elif (w%3==0 and k%3==1):
            s = ((xtrans[w][k])/8) + ((xtrans[w][k + 1])/8) + ((xtrans[w][k + 2])/20) + ((xtrans[w][k + 3])/8) + ((xtrans[w][k + 4])/8) + ((xtrans[w][k + 5])/20)\
              + ((xtrans[w + 1][k])/20) + ((xtrans[w + 1][k + 1])/20) + ((xtrans[w + 1][k + 2])/8) + ((xtrans[w + 1][k + 3])/20) + ((xtrans[w + 1][k + 4])/20) + ((xtrans[w + 1][k + 5])/8) \
              + ((xtrans[w + 2][k])/20) + ((xtrans[w + 2][k + 1])/20) + ((xtrans[w + 2][k + 2])/8) + ((xtrans[w + 2][k + 3])/20) + ((xtrans[w + 2][k + 4])/20) + ((xtrans[w + 2][k + 5])/8) \
              + ((xtrans[w + 3][k])/8) + ((xtrans[w + 3][k + 1])/8) + ((xtrans[w + 3][k + 2])/20) + ((xtrans[w + 3][k + 3])/8) + ((xtrans[w + 3][k + 4])/8) + ((xtrans[w + 3][k + 5])/20) \
              + ((xtrans[w + 4][k])/20) + ((xtrans[w + 4][k + 1])/20) + ((xtrans[w + 4][k + 2])/8) + ((xtrans[w + 4][k + 3])/20) + ((xtrans[w + 4][k + 4])/20) + ((xtrans[w + 4][k + 5])/8) \
              + ((xtrans[w + 5][k])/20) + ((xtrans[w + 5][k + 1])/20) + ((xtrans[w + 5][k + 2])/8) + ((xtrans[w + 5][k + 3])/20) + ((xtrans[w + 5][k + 4])/20) + ((xtrans[w + 5][k + 5])/8)
        elif (w%3==0 and k%3==2):
            s = ((xtrans[w][k])/8) + ((xtrans[w][k + 1])/20) + ((xtrans[w][k + 2])/8) + ((xtrans[w][k + 3])/8) + ((xtrans[w][k + 4])/20) + ((xtrans[w][k + 5])/8)\
              + ((xtrans[w + 1][k])/20) + ((xtrans[w + 1][k + 1])/8) + ((xtrans[w + 1][k + 2])/20) + ((xtrans[w + 1][k + 3])/20) + ((xtrans[w + 1][k + 4])/8) + ((xtrans[w + 1][k + 5])/20) \
              + ((xtrans[w + 2][k])/20) + ((xtrans[w + 2][k + 1])/8) + ((xtrans[w + 2][k + 2])/20) + ((xtrans[w + 2][k + 3])/20) + ((xtrans[w + 2][k + 4])/8) + ((xtrans[w + 2][k + 5])/20) \
              + ((xtrans[w + 3][k])/8) + ((xtrans[w + 3][k + 1])/20) + ((xtrans[w + 3][k + 2])/8) + ((xtrans[w + 3][k + 3])/8) + ((xtrans[w + 3][k + 4])/20) + ((xtrans[w + 3][k + 5])/8) \
              + ((xtrans[w + 4][k])/20) + ((xtrans[w + 4][k + 1])/8) + ((xtrans[w + 4][k + 2])/20) + ((xtrans[w + 4][k + 3])/20) + ((xtrans[w + 4][k + 4])/8) + ((xtrans[w + 4][k + 5])/20) \
              + ((xtrans[w + 5][k])/20) + ((xtrans[w + 5][k + 1])/8) + ((xtrans[w + 5][k + 2])/20) + ((xtrans[w + 5][k + 3])/20) + ((xtrans[w + 5][k + 4])/8) + ((xtrans[w + 5][k + 5])/20)
        elif (w%3==1 and k%3==0):
            s = ((xtrans[w][k])/8) + ((xtrans[w][k + 1])/20) + ((xtrans[w][k + 2])/20) + ((xtrans[w][k + 3])/8) + ((xtrans[w][k + 4])/20) + ((xtrans[w][k + 5])/20)\
              + ((xtrans[w + 1][k])/8) + ((xtrans[w + 1][k + 1])/20) + ((xtrans[w + 1][k + 2])/20) + ((xtrans[w + 1][k + 3])/8) + ((xtrans[w + 1][k + 4])/20) + ((xtrans[w + 1][k + 5])/20) \
              + ((xtrans[w + 2][k])/20) + ((xtrans[w + 2][k + 1])/8) + ((xtrans[w + 2][k + 2])/8) + ((xtrans[w + 2][k + 3])/20) + ((xtrans[w + 2][k + 4])/8) + ((xtrans[w + 2][k + 5])/8) \
              + ((xtrans[w + 3][k])/8) + ((xtrans[w + 3][k + 1])/20) + ((xtrans[w + 3][k + 2])/20) + ((xtrans[w + 3][k + 3])/8) + ((xtrans[w + 3][k + 4])/20) + ((xtrans[w + 3][k + 5])/20) \
              + ((xtrans[w + 4][k])/8) + ((xtrans[w + 4][k + 1])/20) + ((xtrans[w + 4][k + 2])/20) + ((xtrans[w + 4][k + 3])/8) + ((xtrans[w + 4][k + 4])/20) + ((xtrans[w + 4][k + 5])/20) \
              + ((xtrans[w + 5][k])/20) + ((xtrans[w + 5][k + 1])/8) + ((xtrans[w + 5][k + 2])/8) + ((xtrans[w + 5][k + 3])/20) + ((xtrans[w + 5][k + 4])/8) + ((xtrans[w + 5][k + 5])/8)
        elif (w%3==1 and k%3==1):
            s = ((xtrans[w][k])/20) + ((xtrans[w][k + 1])/20) + ((xtrans[w][k + 2])/8) + ((xtrans[w][k + 3])/20) + ((xtrans[w][k + 4])/20) + ((xtrans[w][k + 5])/8)\
              + ((xtrans[w + 1][k])/20) + ((xtrans[w + 1][k + 1])/20) + ((xtrans[w + 1][k + 2])/8) + ((xtrans[w + 1][k + 3])/20) + ((xtrans[w + 1][k + 4])/20) + ((xtrans[w + 1][k + 5])/8) \
              + ((xtrans[w + 2][k])/8) + ((xtrans[w + 2][k + 1])/8) + ((xtrans[w + 2][k + 2])/20) + ((xtrans[w + 2][k + 3])/8) + ((xtrans[w + 2][k + 4])/8) + ((xtrans[w + 2][k + 5])/20) \
              + ((xtrans[w + 3][k])/20) + ((xtrans[w + 3][k + 1])/20) + ((xtrans[w + 3][k + 2])/8) + ((xtrans[w + 3][k + 3])/20) + ((xtrans[w + 3][k + 4])/20) + ((xtrans[w + 3][k + 5])/8) \
              + ((xtrans[w + 4][k])/20) + ((xtrans[w + 4][k + 1])/20) + ((xtrans[w + 4][k + 2])/8) + ((xtrans[w + 4][k + 3])/20) + ((xtrans[w + 4][k + 4])/20) + ((xtrans[w + 4][k + 5])/8) \
              + ((xtrans[w + 5][k])/8) + ((xtrans[w + 5][k + 1])/8) + ((xtrans[w + 5][k + 2])/20) + ((xtrans[w + 5][k + 3])/8) + ((xtrans[w + 5][k + 4])/8) + ((xtrans[w + 5][k + 5])/20)
        elif (w%3==1 and k%3==2):
            s = ((xtrans[w][k]) / 20) + ((xtrans[w][k + 1]) / 8) + ((xtrans[w][k + 2]) / 20) + ((xtrans[w][k + 3]) / 20) + ((xtrans[w][k + 4]) / 8) + ((xtrans[w][k + 5]) / 20) \
              + ((xtrans[w + 1][k]) / 20) + ((xtrans[w + 1][k + 1]) / 8) + ((xtrans[w + 1][k + 2]) / 20) + ((xtrans[w + 1][k + 3]) / 20) + ((xtrans[w + 1][k + 4]) / 8) + ((xtrans[w + 1][k + 5]) / 20) \
              + ((xtrans[w + 2][k]) / 8) + ((xtrans[w + 2][k + 1]) / 20) + ((xtrans[w + 2][k + 2]) / 8) + ((xtrans[w + 2][k + 3]) / 8) + ((xtrans[w + 2][k + 4]) / 20) + ((xtrans[w + 2][k + 5]) / 8) \
              + ((xtrans[w + 3][k]) / 20) + ((xtrans[w + 3][k + 1]) / 8) + ((xtrans[w + 3][k + 2]) / 20) + ((xtrans[w + 3][k + 3]) / 20) + ((xtrans[w + 3][k + 4]) / 8) + ((xtrans[w + 3][k + 5]) / 20) \
              + ((xtrans[w + 4][k]) / 20) + ((xtrans[w + 4][k + 1]) / 8) + ((xtrans[w + 4][k + 2]) / 20) + ((xtrans[w + 4][k + 3]) / 20) + ((xtrans[w + 4][k + 4]) / 8) + ((xtrans[w + 4][k + 5]) / 20) \
              + ((xtrans[w + 5][k]) / 8) + ((xtrans[w + 5][k + 1]) / 20) + ((xtrans[w + 5][k + 2]) / 8) + ((xtrans[w + 5][k + 3]) / 8) + ((xtrans[w + 5][k + 4]) / 20) + ((xtrans[w + 5][k + 5]) / 8)
        elif (w%3==2 and k%3==0):
            s = ((xtrans[w][k])/8) + ((xtrans[w][k + 1])/20) + ((xtrans[w][k + 2])/20) + ((xtrans[w][k + 3])/8) + ((xtrans[w][k + 4])/20) + ((xtrans[w][k + 5])/20)\
              + ((xtrans[w + 1][k])/20) + ((xtrans[w + 1][k + 1])/8) + ((xtrans[w + 1][k + 2])/8) + ((xtrans[w + 1][k + 3])/20) + ((xtrans[w + 1][k + 4])/8) + ((xtrans[w + 1][k + 5])/8) \
              + ((xtrans[w + 2][k])/8) + ((xtrans[w + 2][k + 1])/20) + ((xtrans[w + 2][k + 2])/20) + ((xtrans[w + 2][k + 3])/8) + ((xtrans[w + 2][k + 4])/20) + ((xtrans[w + 2][k + 5])/20) \
              + ((xtrans[w + 3][k])/8) + ((xtrans[w + 3][k + 1])/20) + ((xtrans[w + 3][k + 2])/20) + ((xtrans[w + 3][k + 3])/8) + ((xtrans[w + 3][k + 4])/20) + ((xtrans[w + 3][k + 5])/20) \
              + ((xtrans[w + 4][k])/20) + ((xtrans[w + 4][k + 1])/8) + ((xtrans[w + 4][k + 2])/8) + ((xtrans[w + 4][k + 3])/20) + ((xtrans[w + 4][k + 4])/8) + ((xtrans[w + 4][k + 5])/8) \
              + ((xtrans[w + 5][k])/8) + ((xtrans[w + 5][k + 1])/20) + ((xtrans[w + 5][k + 2])/20) + ((xtrans[w + 5][k + 3])/8) + ((xtrans[w + 5][k + 4])/20) + ((xtrans[w + 5][k + 5])/20)
        elif (w%3==2 and k%3==1):
            s = ((xtrans[w][k])/20) + ((xtrans[w][k + 1])/20) + ((xtrans[w][k + 2])/8) + ((xtrans[w][k + 3])/20) + ((xtrans[w][k + 4])/20) + ((xtrans[w][k + 5])/8)\
              + ((xtrans[w + 1][k])/8) + ((xtrans[w + 1][k + 1])/8) + ((xtrans[w + 1][k + 2])/20) + ((xtrans[w + 1][k + 3])/8) + ((xtrans[w + 1][k + 4])/8) + ((xtrans[w + 1][k + 5])/20) \
              + ((xtrans[w + 2][k])/20) + ((xtrans[w + 2][k + 1])/20) + ((xtrans[w + 2][k + 2])/8) + ((xtrans[w + 2][k + 3])/20) + ((xtrans[w + 2][k + 4])/20) + ((xtrans[w + 2][k + 5])/8) \
              + ((xtrans[w + 3][k])/20) + ((xtrans[w + 3][k + 1])/20) + ((xtrans[w + 3][k + 2])/8) + ((xtrans[w + 3][k + 3])/20) + ((xtrans[w + 3][k + 4])/20) + ((xtrans[w + 3][k + 5])/8) \
              + ((xtrans[w + 4][k])/8) + ((xtrans[w + 4][k + 1])/8) + ((xtrans[w + 4][k + 2])/20) + ((xtrans[w + 4][k + 3])/8) + ((xtrans[w + 4][k + 4])/8) + ((xtrans[w + 4][k + 5])/20) \
              + ((xtrans[w + 5][k])/20) + ((xtrans[w + 5][k + 1])/20) + ((xtrans[w + 5][k + 2])/8) + ((xtrans[w + 5][k + 3])/20) + ((xtrans[w + 5][k + 4])/20) + ((xtrans[w + 5][k + 5])/8)
        elif (w%3==2 and k%3==2):
            s = ((xtrans[w][k])/20) + ((xtrans[w][k + 1])/8) + ((xtrans[w][k + 2])/20) + ((xtrans[w][k + 3])/20) + ((xtrans[w][k + 4])/8) + ((xtrans[w][k + 5])/20)\
              + ((xtrans[w + 1][k])/8) + ((xtrans[w + 1][k + 1])/20) + ((xtrans[w + 1][k + 2])/8) + ((xtrans[w + 1][k + 3])/8) + ((xtrans[w + 1][k + 4])/20) + ((xtrans[w + 1][k + 5])/8) \
              + ((xtrans[w + 2][k])/20) + ((xtrans[w + 2][k + 1])/8) + ((xtrans[w + 2][k + 2])/20) + ((xtrans[w + 2][k + 3])/20) + ((xtrans[w + 2][k + 4])/8) + ((xtrans[w + 2][k + 5])/20) \
              + ((xtrans[w + 3][k])/20) + ((xtrans[w + 3][k + 1])/8) + ((xtrans[w + 3][k + 2])/20) + ((xtrans[w + 3][k + 3])/20) + ((xtrans[w + 3][k + 4])/8) + ((xtrans[w + 3][k + 5])/20) \
              + ((xtrans[w + 4][k])/8) + ((xtrans[w + 4][k + 1])/20) + ((xtrans[w + 4][k + 2])/8) + ((xtrans[w + 4][k + 3])/8) + ((xtrans[w + 4][k + 4])/20) + ((xtrans[w + 4][k + 5])/8) \
              + ((xtrans[w + 5][k])/20) + ((xtrans[w + 5][k + 1])/8) + ((xtrans[w + 5][k + 2])/20) + ((xtrans[w + 5][k + 3])/20) + ((xtrans[w + 5][k + 4])/8) + ((xtrans[w + 5][k + 5])/20)
        elif (w >= size[0] - 5) or (k >= size[1] - 5):
            s = ((xtrans[w][k]) / 20) + ((xtrans[w][k - 1]) / 8) + ((xtrans[w][k - 2]) / 20) + ((xtrans[w][k - 3]) / 20) + ((xtrans[w][k - 4]) / 8) + ((xtrans[w][k - 5]) / 20)
        xtrans[w][k] = [s[0], s[1], s[2]]
        s=[0, 0, 0]

for w in range (0, size[0]):
    for k in range((size[1]-5), size[1]):
       xtrans[w][k] = img[w][k]
for w in range (size[0]-5, size[0]):
    xtrans[w] = img[w]



cv2.imshow("Original", img)
cv2.imshow("Bayer filter", bayer)
cv2.imshow("Difference Bayer", img-bayer)
#cv2.waitKey(0)

#cv2.imshow("Original", img)
cv2.imshow("Xtrans filter", xtrans)
cv2.imshow("Diffrence Xtrans", img-xtrans)
cv2.waitKey(0)

