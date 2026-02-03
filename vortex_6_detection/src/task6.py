{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fmodern\fcharset0 Courier;}
{\colortbl;\red255\green255\blue255;\red195\green123\blue90;\red19\green20\blue21;\red174\green176\blue183;
\red71\green149\blue242;\red38\green157\blue169;\red89\green158\blue96;\red117\green114\blue185;\red152\green54\blue29;
}
{\*\expandedcolortbl;;\csgenericrgb\c76471\c48235\c35294;\csgenericrgb\c7451\c7843\c8235;\csgenericrgb\c68235\c69020\c71765;
\csgenericrgb\c27843\c58431\c94902;\csgenericrgb\c14902\c61569\c66275;\csgenericrgb\c34902\c61961\c37647;\csgenericrgb\c45882\c44706\c72549;\csgenericrgb\c59608\c21176\c11373;
}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx560\tx1120\tx1680\tx2240\tx2800\tx3360\tx3920\tx4480\tx5040\tx5600\tx6160\tx6720\pardirnatural\partightenfactor0

\f0\fs26 \cf2 \cb3 import \cf4 cv2 \cf2 as \cf4 cv\
\cf2 import \cf4 numpy \cf2 as \cf4 np\
\
\cf2 def \cf5 contour\cf4 (contours, img_shape, min_area=\cf6 300\cf4 ):\
    h, w = img_shape[:\cf6 2\cf4 ]\
    img_cx, img_cy = w // \cf6 2\cf4 , h // \cf6 2\
\
    \cf4 best = \cf2 None\
    \cf4 best_dist = \cf2 None\
\
    for \cf4 cnt \cf2 in \cf4 contours:\
        area = cv.contourArea(cnt)\
        \cf2 if \cf4 area < min_area:\
            \cf2 continue\
\
        \cf4 x, y, bw, bh = cv.boundingRect(cnt)\
        cx = x + bw // \cf6 2\
        \cf4 cy = y + bh // \cf6 2\
\
        \cf4 dist = (cx - img_cx) ** \cf6 2 \cf4 + (cy - img_cy) ** \cf6 2\
\
        \cf2 if \cf4 best_dist \cf2 is None or \cf4 dist < best_dist:\
            best_dist = dist\
            best = cnt\
\
    \cf2 return \cf4 best\
\
\cf2 def \cf5 detect_shape\cf4 (cnt):\
    area = cv.contourArea(cnt)\
    \cf2 if \cf4 area < \cf6 500\cf4 :\
        \cf2 return \cf7 "noise"\
\
    \cf4 peri = cv.arcLength(cnt, \cf2 True\cf4 )\
    approx = cv.approxPolyDP(cnt, \cf6 0.02 \cf4 * peri, \cf2 True\cf4 )\
    v = \cf8 len\cf4 (approx)\
\
    \cf2 if \cf4 v == \cf6 3\cf4 :\
        \cf2 return \cf7 "triangle"\
\
    \cf2 if \cf4 v == \cf6 4\cf4 :\
        x, y, w, h = cv.boundingRect(approx)\
        ratio = w / \cf8 float\cf4 (h)\
        \cf2 if \cf6 0.95 \cf4 < ratio < \cf6 1.05\cf4 :\
            \cf2 return \cf7 "square"\
        \cf2 return \cf7 "rectangle"\
\
    \cf4 circularity = \cf6 4 \cf4 * np.pi * area / (peri * peri)\
    \cf2 if \cf4 circularity > \cf6 0.78\cf4 :\
        \cf2 return \cf7 "circle"\
\
    \cf2 return \cf7 "star"\
\
\cf4 img_path = \cf7 "Resources/clean_shape (10).jpg"\
\
\cf4 img = cv.imread(img_path)\
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)\
\
_, th = cv.threshold(gray, \cf6 0\cf4 , \cf6 255\cf4 , cv.THRESH_BINARY + cv.THRESH_OTSU)\
th = cv.bitwise_not(th)\
\
contours, _ = cv.findContours(th, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)\
\
best = contour(contours, img.shape, \cf9 min_area\cf4 =\cf6 300\cf4 )\
\
label = detect_shape(best)\
\cf8 print\cf4 (\cf7 "Detected:"\cf4 , label)\
\
out = img.copy()\
cv.drawContours(out, [best], -\cf6 1\cf4 , (\cf6 0\cf4 , \cf6 255\cf4 , \cf6 0\cf4 ), \cf6 3\cf4 )\
cv.putText(out, label.upper(), (\cf6 10\cf4 , \cf6 40\cf4 ), cv.FONT_HERSHEY_SIMPLEX, \cf6 1.2\cf4 , (\cf6 0\cf4 , \cf6 0\cf4 , \cf6 255\cf4 ), \cf6 3\cf4 )\
\
cv.imshow(\cf7 "gray"\cf4 , gray)\
cv.imshow(\cf7 "th"\cf4 , th)\
cv.imshow(\cf7 "result"\cf4 , out)\
cv.waitKey(\cf6 0\cf4 )\
\
}