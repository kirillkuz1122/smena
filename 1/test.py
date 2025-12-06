import cv2 as cv

img = cv.imread("C:\\programming\\python\\smena 25\\1\\data\\img.jpg")
resize = cv.resize(img, (600, 600))
rotate_1 = cv.rotate(resize, cv.ROTATE_90_CLOCKWISE)
rotate_2 = cv.rotate(resize, cv.ROTATE_90_COUNTERCLOCKWISE)

angle=3
(h,w) = resize.shape[:2]
center = (w//2,h//2)
M = cv.getRotationMatrix2D(center, angle, 1.0)
rotated_3 = cv.warpAffine(resize, M, (w, h))

flip = cv.flip(resize, -11)
crop = resize[100:400, 100:400]

cv.imshow("img", img)
cv.imshow("resize", resize)
cv.imshow("rotate_1", rotate_1)
cv.imshow("rotate_2", rotate_2)
cv.imshow("rotated_3", rotated_3)
cv.imshow("flip", flip)
cv.imshow("crop", crop)

cv.waitKey(0)
cv.destroyAllWindows()