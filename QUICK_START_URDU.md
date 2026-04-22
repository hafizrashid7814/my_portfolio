# 🚀 Quick Start Guide - شروعات کرنے کا طریقہ

## مرحلہ 1: Flask Upload Server چلانا

### Git Bash یا PowerShell میں:
```bash
cd "D:\PC DATA\markdown\Portfolio\mera_portfolio"
pip install -r requirements.txt
python upload_server.py
```

**اگر Flask پہلے سے install ہے تو براہ راست:**
```bash
python upload_server.py
```

➜ Upload سرور شروع ہو جائے گا: **http://localhost:5000**

---

## مرحلہ 2: MkDocs Portfolio چلانا

### نیا Terminal/Tab کھولیں اور:

```bash
cd "D:\PC DATA\markdown\Portfolio\mera_portfolio"
mkdocs serve
```

➜ آپ کا Portfolio open ہوگا: **http://localhost:8000**

---

## مرحلہ 3: فائلیں Upload کریں

1. **http://localhost:5000** پر جائیں
2. **Project منتخب کریں** (Dareen Mall, BOQ, etc.)
3. **File Category منتخب کریں** (HVAC, Electrical, etc.)
4. **PDF/JPG/PNG فائل منتخب کریں**
5. **فائل کا نام دیں** (مثلاً: HVAC-Final-Design)
6. **Upload کریں** ✓

### مثال:
```
Project: 01 - Dareen Mall BHPC
Category: HVAC Drawing
File: BHPC-HVAC-Layout.pdf
Name: HVAC Layout Final
```

---

## 📂 فائلوں کی تنظیم

آپ کی files خودکار طور پر یہاں جائے گی:

```
docs/projects_data/
├── 1-dareen-mall/         (ڈارین مال)
│   ├── HVAC-Layout.pdf
│   ├── image1.jpg
│   └── image2.jpg
├── 2-boq-estimation/      (BOQ & تخمینہ)
│   ├── BOQ-Sample.xlsx
│   └── Cost-Analysis.pdf
└── 3-general-projects/    (عام پروجیکٹس)
    ├── Portfolio-1.jpg
    └── Portfolio-2.jpg
```

---

## 🔗 Links میں فائلیں شامل کریں

`docs/projects.md` میں اپنی files کو link کریں:

### PDF Download:
```markdown
**Download:** [HVAC-Layout.pdf](/projects_data/1-dareen-mall/HVAC-Layout.pdf)
```

### تصویریں شامل کریں:
```markdown
![HVAC Design](/projects_data/1-dareen-mall/image1.jpg "HVAC Layout")
```

---

## ⚠️ ضروری باتیں

✓ دونوں سرور (Flask + MkDocs) چلتے رہیں  
✓ فائل سائز 10MB سے کم ہو  
✓ صرف PDF, JPG, PNG استعمال کریں  
✓ اچھے نام دیں: "HVAC-Final-v2" ✓ (عام نام مت دیں)

---

## 🎯 اگر مسائل آیں:

### Flask نہ چلے:
```bash
pip install Flask Werkzeug
python upload_server.py
```

### MkDocs نہ چلے:
```bash
pip install mkdocs mkdocs-material
mkdocs serve
```

### دونوں ایک ساتھ چاہتے ہو تو:
```bash
# Terminal 1
python upload_server.py

# Terminal 2  
mkdocs serve
```

---

## 📱 رابطے میں رہیں

- 📧 hafiz.rashid@example.com
- 📞 WhatsApp: +966-595-047131
- 💼 LinkedIn: @mepdraftsman

