"""
汽车满意度分析系统 — 公网链接二维码生成器
使用方法: python generate_qrcode.py
"""
import qrcode
import sys

url = input("请输入你的系统链接（如 https://car-survey-xxxx.vercel.app）：").strip()

if not url:
    print("❌ 链接不能为空")
    sys.exit(1)

if not url.startswith("http"):
    print("⚠️  警告：链接未以 http 开头，自动添加 https://")
    url = "https://" + url

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(fill_color="#1B4F8A", back_color="white")
img.save("我的系统二维码.png")
print(f"✅ 二维码已生成：我的系统二维码.png")
print(f"   链接：{url}")
print("   用微信扫描即可在手机上访问系统！")
