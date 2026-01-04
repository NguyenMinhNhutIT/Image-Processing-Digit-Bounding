# 🔢 Digit Bounding Box Detector

Dự án này thực hiện nhiệm vụ tự động xác định và vẽ khung hình chữ nhật bao quanh từng chữ số trong một hình ảnh cho trước bằng thư viện OpenCV.

## 📋 Yêu cầu bài tập (Task Requirement)
- **Input**: Một file ảnh `input.png` chứa nhiều chữ số và các đường kẻ ngang.
- **Output**: Một file ảnh kết quả với các hình chữ nhật bao quanh từng chữ số đơn lẻ.

## 🧠 Quy trình xử lý (Workflow)
1. **Tiền xử lý (Preprocessing)**: Chuyển ảnh sang thang độ xám (Grayscale) và sử dụng ngưỡng Otsu để nhị phân hóa (Binarization), giúp tách chữ số khỏi nền.
2. **Tìm đường bao (Contour Detection)**: Sử dụng hàm `cv2.findContours` để xác định vùng chứa các chữ số.
3. **Vẽ khung (Bounding Box)**: Sử dụng `cv2.boundingRect` để lấy tọa độ $(x, y, w, h)$ và vẽ hình chữ nhật bao quanh bằng `cv2.rectangle`.
4. **Lọc nhiễu**: Loại bỏ các đối tượng quá nhỏ hoặc các đường kẻ ngang dựa trên diện tích và tỉ lệ khung hình.

## 🖼️ Kết quả (Result)
| Ảnh gốc (Input) | Ảnh kết quả (Output) |
|:---:|:---:|
| ![Input](input.png) | ![Output](output.png) |

## 🚀 Hướng dẫn chạy
```bash
python digit_detector.py

## Tác giả: Nguyễn Minh Nhựt