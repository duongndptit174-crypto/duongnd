# Game Ranking Dashboard - Railway Deployment Guide

## 🚂 Deploy lên Railway (Khuyến nghị)

### Bước 1: Tạo tài khoản Railway
1. Truy cập: https://railway.app
2. Đăng nhập bằng GitHub

### Bước 2: Cài đặt Railway CLI (Tùy chọn)

**Windows (PowerShell):**
```powershell
npm install -g @railway/cli
```

**Hoặc dùng Web UI** (không cần CLI)

---

## 🌐 Option A: Deploy qua Web UI (Dễ nhất)

### Bước 1: Tạo GitHub Repository
1. Tạo repo mới trên GitHub
2. Upload toàn bộ thư mục `build/` lên repo

### Bước 2: Deploy trên Railway
1. Vào Railway Dashboard
2. Click **"New Project"**
3. Chọn **"Deploy from GitHub repo"**
4. Chọn repo vừa tạo
5. Railway sẽ tự động detect Python và deploy

### Bước 3: Lấy Domain
1. Vào tab **Settings** của project
2. Click **"Generate Domain"**
3. Copy domain: `yourapp-production-xxxx.up.railway.app`

**✅ XONG!** Web đã live!

---

## 💻 Option B: Deploy qua CLI

### Bước 1: Login
```bash
railway login
```

### Bước 2: Khởi tạo project
```bash
cd build
railway init
```

### Bước 3: Deploy
```bash
railway up
```

### Bước 4: Tạo domain
```bash
railway domain
```

### Bước 5: Mở web
```bash
railway open
```

---

## 🎯 Render Deployment Guide

### Bước 1: Tạo tài khoản Render
https://render.com

### Bước 2: Tạo Web Service
1. Click **"New +"** → **"Web Service"**
2. Connect GitHub repo
3. Cấu hình:
   - **Name**: game-dashboard
   - **Environment**: Python 3
   - **Build Command**: (để trống)
   - **Start Command**: `python server.py`
   - **Plan**: Free

### Bước 3: Deploy
Click **"Create Web Service"**

**Domain miễn phí**: `yourapp.onrender.com`

---

## 🔧 Cấu hình Nâng cao

### Environment Variables (Nếu cần)
```
PORT=8080
PYTHON_VERSION=3.11.0
```

### Custom Domain (Nếu đã mua)
1. Railway: Settings → Domains → Add Custom Domain
2. Render: Settings → Custom Domain → Add

---

## ✅ Checklist Trước Khi Deploy

- [x] File `Procfile` đã có
- [x] File `runtime.txt` đã có
- [x] File `requirements.txt` đã có
- [x] Server.py đã dùng PORT từ env
- [x] Database `games.db` đã có dữ liệu
- [x] File `index.html` đã sẵn sàng

---

## 🐛 Troubleshooting

### Lỗi: "Application failed to respond"
- Kiểm tra server có đang lắng nghe đúng PORT không
- Xem logs: `railway logs` hoặc Render Dashboard

### Lỗi: "Database locked"
- SQLite không phù hợp cho concurrent requests cao
- Cân nhắc migrate sang PostgreSQL

### Lỗi: "Module not found"
- Kiểm tra `requirements.txt`
- Project này không cần dependencies nào

---

## 📊 Monitoring

### Railway:
```bash
railway logs
railway status
```

### Render:
- Xem logs trực tiếp trên Dashboard
- Auto-deploy khi push code mới

---

## 💰 Chi Phí

### Railway:
- **Free**: $5 credit/tháng (~500 hours)
- **Hobby**: $5/tháng (unlimited)

### Render:
- **Free**: 750 hours/tháng
- **Starter**: $7/tháng

---

## 🚀 Next Steps

Sau khi deploy thành công:

1. **Test API**: `https://your-domain.com/api/games`
2. **Mở Dashboard**: `https://your-domain.com`
3. **Share link** với người khác!

---

## 📞 Cần Hỗ Trợ?

Nếu gặp vấn đề:
1. Check Railway/Render logs
2. Verify database file exists
3. Test API endpoints manually
4. Check browser console (F12)

**Happy Deploying! 🎉**
