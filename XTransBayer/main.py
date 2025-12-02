import cv2

def apply_bayer_filter(img):
    # Mosaicking
    return [[[img[i][j][0], 0, 0] if (i % 2 == 1 and j % 2 == 0) else
             [0, 0, img[i][j][2]] if (i % 2 == 0 and j % 2 == 1) else
             [0, img[i][j][1], 0] for j in range(img.shape[1])] for i in range(img.shape[0])]

def apply_interpolation(img):
    # Nearest neighbour interpolation
    return [[(img[i][j] + img[i][j + 1] + img[i + 1][j] + img[i + 1][j + 1]) / 2 if (i % 2 == 0 and j % 2 == 0) or (i % 2 == 1 and j % 2 == 1) else
             (img[i][j] + img[i][j + 1] / 2 + img[i + 1][j] / 2 + img[i + 1][j + 1]) for j in range(img.shape[1] - 1)] for i in range(img.shape[0] - 1)]

def apply_xtrans_filter(img):
    # Mosaicking
    return [[[img[i][j][0], 0, 0] if (i % 6 == 0 and j % 6 == 1) or (i % 6 == 0 and j % 6 == 5) or (i % 6 == 1 and j % 6 == 3) or (i % 6 == 2 and j % 6 == 0) or (i % 6 == 3 and j % 6 == 2) or (i % 6 == 3 and j % 6 == 4) or (i % 6 == 4 and j % 6 == 0) or (i % 6 == 5 and j % 6 == 3) else
             [0, 0, img[i][j][2]] if (i % 6 == 0 and j % 6 == 2) or (i % 6 == 0 and j % 6 == 4) or (i % 6 == 1 and j % 6 == 0) or (i % 6 == 2 and j % 6 == 3) or (i % 6 == 3 and j % 6 == 1) or (i % 6 == 3 and j % 6 == 5) or (i
