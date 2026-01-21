# Game Ranking Dashboard - Hướng dẫn Triển khai

## 📦 Cấu trúc Build

```
build/
├── index.html              # Giao diện Dashboard chính
├── server.py              # API Server (Python)
├── games.db               # Database SQLite với dữ liệu mẫu
├── games_import.csv       # File CSV dữ liệu (3000 records)
├── init_db.py            # Script khởi tạo database
├── import_csv.py         # Script import dữ liệu từ CSV
├── generate_data.py      # Script tạo dữ liệu giả lập
└── README.md             # File này
```

## 🚀 Cách Chạy

### Bước 1: Khởi động API Server

```bash
cd build
python server.py
```

Server sẽ chạy tại: `http://localhost:8080`

### Bước 2: Mở Dashboard

Mở file `index.html` trong trình duyệt web:
- **Cách 1**: Double-click vào file `index.html`
- **Cách 2**: Kéo thả file vào trình duyệt
- **Cách 3**: Sử dụng Live Server (VS Code extension)

## ✨ Tính năng

### 1. Xem Bảng Xếp Hạng
- Hiển thị Top 100 games theo ngày
- Chọn ngày bất kỳ để xem lịch sử
- Tìm kiếm game theo tên

### 2. Phân Tích Chi Tiết
- Biểu đồ xu hướng thứ hạng (Line Chart)
- Lọc theo 7, 14, hoặc 30 ngày
- So sánh với đối thủ cạnh tranh

### 3. Lịch Sử Top Chart
- Biểu đồ cột theo tuần
- Theo dõi Top 3 games

## 🔧 Quản lý Dữ liệu

### Tạo dữ liệu mới

```bash
python generate_data.py
```

Tham số mặc định:
- 150 games trong pool
- 100 games/ngày (random từ 150)
- 30 ngày lịch sử

### Import dữ liệu vào Database

```bash
python init_db.py      # Khởi tạo database mới
python import_csv.py   # Import từ games_import.csv
```

### Định dạng CSV

```csv
id,date,rank,name,publisher,icon,category,trend,rating
1,2026-01-21,1,Vương Giả Vinh Diệu,Tencent,https://...,MOBA,up,4.8
```

## 🎨 Giao diện

- **Chế độ sáng/tối**: Tự động theo hệ thống hoặc toggle thủ công
- **Responsive**: Hỗ trợ desktop, tablet, mobile
- **Màu sắc**: Tông cam-trắng chuyên nghiệp
- **Biểu đồ**: SVG tương tác với hiệu ứng hover

## 📊 API Endpoints

### GET /api/games
Lấy danh sách games (mặc định: ngày mới nhất)

**Query Parameters:**
- `date` (optional): Ngày cụ thể (YYYY-MM-DD)

**Response:**
```json
[
  {
    "id": 1,
    "name": "Vương Giả Vinh Diệu",
    "org_name": "Tencent",
    "icon": "https://...",
    "category": "MOBA",
    "rank": 1,
    "trend": "up",
    "rating": 4.8,
    "date": "2026-01-21"
  }
]
```

### GET /api/history?id={game_id}
Lấy lịch sử thứ hạng của một game

**Response:**
```json
[
  {"date": "2026-01-21", "rank": 1},
  {"date": "2026-01-20", "rank": 2}
]
```

### GET /api/dates
Lấy danh sách các ngày có dữ liệu

**Response:**
```json
["2026-01-21", "2026-01-20", "2026-01-19"]
```

## 🛠️ Yêu cầu Hệ thống

- **Python**: 3.7+
- **Browser**: Chrome, Firefox, Safari, Edge (phiên bản mới)
- **Dependencies**: Chỉ sử dụng thư viện chuẩn Python (sqlite3, http.server)

## 📝 Lưu ý

1. **CORS**: Server đã bật CORS cho phép truy cập từ mọi nguồn
2. **Port**: Mặc định là 8080, có thể thay đổi trong `server.py`
3. **Database**: SQLite, không cần cài đặt thêm
4. **Icons**: Sử dụng Dicebear API (online) hoặc UI Avatars làm fallback

## 🔒 Bảo mật

⚠️ **Cảnh báo**: Đây là bản demo, không nên deploy trực tiếp lên production:
- Server không có authentication
- CORS mở hoàn toàn
- Không có rate limiting
- Database không được mã hóa

Để deploy production, cần:
- Thêm authentication (JWT, OAuth)
- Giới hạn CORS
- Sử dụng HTTPS
- Thêm caching layer
- Migrate sang database production (PostgreSQL, MySQL)

## 📞 Hỗ trợ

Nếu gặp vấn đề:
1. Kiểm tra server đã chạy chưa
2. Xem console log trong browser (F12)
3. Kiểm tra file `games.db` có tồn tại không
4. Đảm bảo port 8080 không bị chiếm dụng

## 📄 License

MIT License - Tự do sử dụng cho mục đích cá nhân và thương mại.
