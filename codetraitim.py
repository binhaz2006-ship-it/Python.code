import numpy as np
import matplotlib.pyplot as plt

# Tạo nền bầu trời đen
fig, ax = plt.subplots(figsize=(8, 8), facecolor="black")
ax.set_facecolor("black")

# Vẽ các ngôi sao ngẫu nhiên 🌟
num_stars = 800
x_stars = np.random.uniform(-2, 2, num_stars)
y_stars = np.random.uniform(-2, 2, num_stars)
sizes = np.random.uniform(5, 30, num_stars)
colors = np.random.choice(["white", "lightblue", "lightyellow", "pink"], num_stars)
ax.scatter(x_stars, y_stars, s=sizes, c=colors, alpha=0.8)

# Vẽ trái tim bằng phương trình parametric 💖
t = np.linspace(0, 2 * np.pi, 500)
x_heart = 16 * np.sin(t)**3 / 17  # chia cho 17 để vừa khung
y_heart = (13 * np.cos(t) - 5 * np.cos(2*t)
           - 2 * np.cos(3*t) - np.cos(4*t)) / 17

# Hiệu ứng ngân hà: điểm sáng trong tim ✨
num_glow = 300
glow_x = x_heart[np.random.randint(0, len(x_heart), num_glow)] + np.random.normal(0, 0.03, num_glow)
glow_y = y_heart[np.random.randint(0, len(y_heart), num_glow)] + np.random.normal(0, 0.03, num_glow)
ax.scatter(glow_x, glow_y, s=np.random.uniform(20, 80, num_glow),
           c=np.random.choice(["hotpink", "deeppink", "violet", "magenta"], num_glow),
           alpha=0.7)

# Vẽ đường trái tim chính 🌹
ax.plot(x_heart, y_heart, color="deeppink", linewidth=2.5)

# Hiệu ứng chữ trong tim 💕
ax.text(0, 0, "❤️ A YÊU ❤️", color="white", fontsize=18,
        ha="center", va="center", fontweight="bold", family="monospace")

# Ẩn trục
ax.axis("off")

plt.show()
