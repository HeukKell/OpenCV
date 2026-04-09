import cv2
# 전체 이미지를 gray 스케일로 읽는다
img_whole = cv2.imread('../data/Img_whole.png', 0)

img_part = cv2.imread("../data/Img_part.png",0)

# 컬러로 한번더 읽기
img_origin = cv2.imread('../data/Img_whole.png')

result = cv2.matchTemplate(img_whole, img_part, cv2.TM_SQDIFF )

minVal, maxVal, minLoc, maxLoc = cv2.minMaxLoc(result)

# 찾은 좌표값
x,y = minLoc

# 부분이미지의 크기
h,w = img_part.shape

img_origin = cv2.rectangle(img_origin, (x,y), (x+w , y+h), (0,255,0),5)

cv2.imshow("foundImg", img_origin)


cv2.waitKey(0)
cv2.destroyAllWindows()