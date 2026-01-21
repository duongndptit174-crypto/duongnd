# 🚀 Hướng Dẫn Push Code Lên GitHub

## Bước 1: Tạo GitHub Repository

### Cách 1: Qua Web (Khuyến nghị)
1. Truy cập: https://github.com/new
2. Điền thông tin:
   - **Repository name**: `game-ranking-dashboard`
   - **Description**: `Dashboard phân tích xếp hạng game với dữ liệu lịch sử 30 ngày`
   - **Visibility**: Public (hoặc Private nếu muốn)
   - ❌ **KHÔNG** tick "Add a README file"
   - ❌ **KHÔNG** tick "Add .gitignore"
   - ❌ **KHÔNG** tick "Choose a license"
3. Click **"Create repository"**
4. Copy URL repo (VD: `https://github.com/YOUR_USERNAME/game-ranking-dashboard.git`)

---

## Bước 2: Khởi Tạo Git Trong Thư Mục build/

Mở PowerShell/Terminal trong thư mục `build/` và chạy:

```bash
# 1. Khởi tạo Git repository
git init

# 2. Thêm tất cả files
git add .

# 3. Commit lần đầu
git commit -m "Initial commit: Game Ranking Dashboard"

# 4. Đổi tên branch sang main (nếu cần)
git branch -M main

# 5. Kết nối với GitHub repo (THAY YOUR_USERNAME và REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/game-ranking-dashboard.git

# 6. Push code lên GitHub
git push -u origin main
```

---

## Bước 3: Xác Thực GitHub (Nếu Cần)

### Nếu chưa login GitHub:

**Option A: GitHub CLI (Khuyến nghị)**
```bash
# Cài GitHub CLI
winget install GitHub.cli

# Login
gh auth login
```

**Option B: Personal Access Token**
1. Vào: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Chọn scopes: `repo`, `workflow`
4. Copy token
5. Khi push, dùng token làm password

---

## Bước 4: Verify

Sau khi push thành công:
1. Vào repo trên GitHub
2. Kiểm tra files đã được upload
3. Sẵn sàng deploy lên Railway!

---

## 🐛 Troubleshooting

### Lỗi: "fatal: not a git repository"
```bash
git init
```

### Lỗi: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

### Lỗi: "Authentication failed"
- Dùng GitHub CLI: `gh auth login`
- Hoặc dùng Personal Access Token

---

## ✅ Checklist

- [ ] Đã tạo GitHub repo
- [ ] Đã copy URL repo
- [ ] Đã chạy `git init`
- [ ] Đã chạy `git add .`
- [ ] Đã chạy `git commit`
- [ ] Đã chạy `git remote add origin`
- [ ] Đã chạy `git push -u origin main`
- [ ] Verify trên GitHub

---

## 🎯 Sau Khi Push Xong

Tiếp tục với Railway deployment:
1. Vào https://railway.app
2. New Project → Deploy from GitHub repo
3. Chọn repo vừa tạo
4. Railway tự động deploy!

**Chúc mừng! 🎉**
