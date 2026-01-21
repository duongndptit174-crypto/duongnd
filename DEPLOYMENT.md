# Hướng dẫn Deploy Dashboard lên Internet

## 🚀 Option 1: Vercel (Miễn phí, Dễ nhất)

### Bước 1: Chuẩn bị
1. Tạo tài khoản tại: https://vercel.com
2. Cài đặt Vercel CLI:
   ```bash
   npm install -g vercel
   ```

### Bước 2: Tạo API endpoint cho Vercel
Tạo file `api/games.js`:
```javascript
const sqlite3 = require('sqlite3');
const path = require('path');

export default function handler(req, res) {
  const db = new sqlite3.Database(path.join(__dirname, '../games.db'));
  const { date } = req.query;
  
  let query = `
    SELECT g.id, g.name, g.publisher, g.icon, g.category, r.rank, r.trend, r.rating, r.record_date
    FROM games g
    JOIN daily_ranks r ON g.id = r.game_id
  `;
  
  if (date) {
    query += ` WHERE r.record_date = ?`;
    db.all(query, [date], (err, rows) => {
      if (err) return res.status(500).json({ error: err.message });
      res.json(rows);
    });
  } else {
    query += ` WHERE r.record_date = (SELECT MAX(record_date) FROM daily_ranks WHERE game_id = g.id)`;
    db.all(query, (err, rows) => {
      if (err) return res.status(500).json({ error: err.message });
      res.json(rows);
    });
  }
}
```

### Bước 3: Deploy
```bash
cd build
vercel
```

**Domain miễn phí**: `your-project.vercel.app`

---

## 🔥 Option 2: Netlify (Miễn phí, Tốt cho Static)

### Bước 1: Tạo tài khoản
https://www.netlify.com

### Bước 2: Deploy
1. Kéo thả thư mục `build` vào Netlify
2. Hoặc dùng CLI:
   ```bash
   npm install -g netlify-cli
   netlify deploy --prod
   ```

**Domain miễn phí**: `your-project.netlify.app`

**Lưu ý**: Netlify không hỗ trợ Python backend, cần chuyển sang serverless functions.

---

## 💎 Option 3: Railway (Miễn phí $5/tháng credit)

### Bước 1: Tạo tài khoản
https://railway.app

### Bước 2: Tạo file `railway.json`
```json
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "python server.py",
    "restartPolicyType": "ON_FAILURE"
  }
}
```

### Bước 3: Deploy
1. Kết nối GitHub repo
2. Hoặc dùng CLI:
   ```bash
   npm install -g @railway/cli
   railway login
   railway init
   railway up
   ```

**Domain miễn phí**: `your-project.up.railway.app`

---

## 🌟 Option 4: Render (Miễn phí)

### Bước 1: Tạo tài khoản
https://render.com

### Bước 2: Tạo `render.yaml`
```yaml
services:
  - type: web
    name: game-dashboard
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python server.py
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
```

### Bước 3: Tạo `requirements.txt`
```
# Không cần dependencies (chỉ dùng stdlib)
```

**Domain miễn phí**: `your-project.onrender.com`

---

## 🏢 Option 5: Mua Domain Riêng

### Nhà cung cấp domain phổ biến:
1. **Namecheap** - $8-12/năm
2. **GoDaddy** - $10-15/năm  
3. **Google Domains** - $12/năm
4. **Cloudflare** - $8-10/năm (rẻ nhất)

### Sau khi mua domain:
1. Trỏ DNS về server deploy (Vercel/Railway/Render)
2. Hoặc dùng Cloudflare Pages để host

---

## 🎯 Khuyến Nghị Cho Bạn

### Cho Demo/Test:
✅ **Vercel** hoặc **Railway** (hỗ trợ Python backend)

### Cho Production:
1. Deploy backend lên **Railway** hoặc **Render**
2. Deploy frontend lên **Vercel** hoặc **Netlify**
3. Mua domain tại **Cloudflare** ($8/năm)
4. Kết nối domain với deployment

---

## 📝 Lưu Ý Quan Trọng

### Database:
- SQLite không phù hợp cho production scale lớn
- Nên migrate sang PostgreSQL (miễn phí trên Railway/Render)
- Hoặc dùng Supabase (PostgreSQL managed, miễn phí)

### Security:
- Thêm rate limiting
- Bật HTTPS (tự động trên các platform trên)
- Thêm authentication nếu cần

### Performance:
- Thêm caching (Redis)
- Optimize database queries
- Sử dụng CDN cho static assets

---

## 🚀 Quick Start (Fastest Way)

```bash
# 1. Tạo tài khoản Railway
# 2. Install CLI
npm install -g @railway/cli

# 3. Deploy
cd build
railway login
railway init
railway up

# 4. Lấy domain
railway domain
```

**Xong!** Bạn sẽ có domain dạng: `game-dashboard-production-xxxx.up.railway.app`

---

## 💰 Chi Phí Ước Tính

| Platform | Miễn Phí | Trả Phí |
|----------|----------|---------|
| Vercel | ✅ Unlimited | $20/tháng (Pro) |
| Railway | ✅ $5 credit/tháng | $5/tháng (Hobby) |
| Render | ✅ 750h/tháng | $7/tháng (Starter) |
| Netlify | ✅ 100GB/tháng | $19/tháng (Pro) |

**Domain riêng**: $8-15/năm

---

## 📞 Cần Giúp Đỡ?

Nếu bạn muốn tôi giúp:
1. Setup cụ thể cho một platform
2. Chuyển đổi backend sang serverless
3. Tối ưu cho production

Hãy cho tôi biết bạn chọn platform nào!
