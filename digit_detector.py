import cv2
import numpy as np

def process_image():
    image1 = cv2.imread("input2.png")

    # Cắt ảnh thành 6 phần
    img_crop1 = image1[:280, :235, :]
    img_crop2 = image1[280:, :235, :]
    img_crop3 = image1[:280, 235:, :]
    # Cắt góc dưới phải của ảnh thành 3 phần
    img_crop4 = image1[280:480, 235:, :]
    img_crop5 = image1[480:, 235:460, :]
    img_crop6 = image1[480:, 460:, :]

    # Chuyển đổi từng phần sang thang xám
    img_gray1 = cv2.cvtColor(img_crop1, cv2.COLOR_BGR2GRAY)
    img_gray2 = cv2.cvtColor(img_crop2, cv2.COLOR_BGR2GRAY)
    img_gray3 = cv2.cvtColor(img_crop3, cv2.COLOR_BGR2GRAY)
    img_gray4 = cv2.cvtColor(img_crop4, cv2.COLOR_BGR2GRAY)
    img_gray5 = cv2.cvtColor(img_crop5, cv2.COLOR_BGR2GRAY)
    img_gray6 = cv2.cvtColor(img_crop6, cv2.COLOR_BGR2GRAY)

    # Ngưỡng từng ảnh
    th1 = cv2.adaptiveThreshold(img_gray1 ,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,2)
    th2 = cv2.adaptiveThreshold(img_gray2 ,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,2)
    th3 = cv2.adaptiveThreshold(img_gray3 ,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,2)
    th4 = cv2.adaptiveThreshold(img_gray4 ,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,2)
    th5 = cv2.adaptiveThreshold(img_gray5 ,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,2)
    th6 = cv2.adaptiveThreshold(img_gray6 ,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,2)

    # Kernel xử lý từng ảnh
    kernel = np.ones((4,4),np.uint8)
    kernel2 = np.ones((2,3),np.uint8)
    kernel3 = np.ones((4,4),np.uint8)
    kernel4 = np.ones((5,4),np.uint8)
    kernel5 = np.ones((5,5),np.uint8)
    kernel6 = np.ones((3,3),np.uint8)

    # Xử lý ảnh
    # Ảnh crop 1
    closing = cv2.morphologyEx(th1, cv2.MORPH_CLOSE, kernel2)
    erosion = cv2.erode(closing,kernel,iterations = 1)
    # Ảnh crop 2
    closing2 = cv2.morphologyEx(th2, cv2.MORPH_CLOSE, kernel2)
    # Ảnh crop 3
    closing3 = cv2.morphologyEx(th3, cv2.MORPH_CLOSE, kernel2)
    # Ảnh crop 4
    closing4 = cv2.morphologyEx(th4, cv2.MORPH_CLOSE, kernel3)
    # Ảnh crop 5
    closing5 = cv2.morphologyEx(th5, cv2.MORPH_CLOSE, kernel4)
    dilation_image = cv2.dilate(closing5, kernel6, iterations=1)
    # Ảnh crop 6
    closing6 = cv2.morphologyEx(th6, cv2.MORPH_CLOSE, kernel5)  

    # Ghép các phần của hình ảnh
    img_concat = cv2.hconcat([dilation_image,closing6])
    img_concat2 = cv2.vconcat([closing4,img_concat])
    img_concat3 = cv2.hconcat([erosion,closing3])
    img_concat4 = cv2.hconcat([closing2, img_concat2])
    img_final = cv2.vconcat([img_concat3, img_concat4])

    blurred = cv2.GaussianBlur(img_final, (5, 5), 0)
    
    edged = cv2.Canny(blurred, 30, 150)
    contours, _ = cv2.findContours(edged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        x, y, w, h = cv2.boundingRect(contour)
        if 1000 < w * h < 5500 and 23 < w < 200 and h < 100:
            cv2.rectangle(image1, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.imwrite("Output2.png", image1)

if __name__ == "__main__":
    process_image()
