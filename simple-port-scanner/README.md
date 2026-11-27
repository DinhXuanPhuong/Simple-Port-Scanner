# Simple Port Scanner

Trình quét cổng TCP bằng Python để hiểu cách kiểm tra dịch vụ đang mở trên một máy.

## Cách hoạt động
- Kết nối thử tới từng cổng bằng nhiều luồng song song, cổng nào kết nối được thì xem là đang mở.
- Hiển thị tên dịch vụ phổ biến của cổng (22 là ssh, 80 là http...).
- **Có chốt an toàn**: mặc định chỉ quét địa chỉ nội bộ hoặc localhost. Muốn quét đích khác phải thêm `--authorized`, và chỉ nên làm khi có sự cho phép bằng văn bản.

## Chạy
```
python portscan.py 127.0.0.1 -p 1-1024
python test_portscan.py
```

## Lưu ý
Quét cổng hệ thống không thuộc quyền của mình có thể vi phạm pháp luật. Chỉ dùng trên máy của chính mình, máy ảo trong lab, hoặc môi trường học tập hợp pháp.

Tác giả: Đinh Xuân Phương
