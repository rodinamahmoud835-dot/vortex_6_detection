{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 **Description:**  \
This task detects and classifies a geometric shape in a given image.\
The solution assumes the target shape is located near the center of the image.\
Shape detection is performed **without color segmentation**, using grayscale\
thresholding and contour-based features.\
\
**Detection Pipeline:**\
- Convert the image to grayscale\
- Apply Otsu thresholding to obtain a binary image\
- Extract external contours from the binary image\
- Select the contour closest to the image center\
- Classify the shape using contour features:\
  - Number of polygon vertices (triangle, square, rectangle)\
  - Circularity measure for circle detection\
- Display the detected contour and shape label on the image\
\
\
**video:**\
https://drive.google.com/file/d/1CgJZha91U9-h38R45o-lWOToxy39vPNL/view?usp=sharing }