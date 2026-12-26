import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress
from pathlib import Path

folder = Path(__file__).resolve().parent

# ==========================================
# 1. 读取累计交换能量
# ==========================================

energy = np.loadtxt(folder / "kappa_energy.dat")

step = energy[:, 0]
Q = energy[:, 1]
time = energy[:, 2]
area = energy[:, 3]
height = energy[:, 4]

# 选择后100000步作为候选稳态统计区间
mask = step >= 100000

if step[-1] != 200000 or not np.any(step == 100000):
    raise ValueError("请检查模拟是否完整运行")

t = time[mask]
q = Q[mask]

A = np.mean(area[mask])
Lz = np.mean(height[mask])

# ==========================================
# 2. 拟合累计交换能量随时间的变化
# ==========================================

fit_Q = linregress(t, q)

# 单位时间交换的能量
dQ_dt = abs(fit_Q.slope)

# 单向热流密度
J = dQ_dt / (2 * A)

# ==========================================
# 3. 读取温度分布数据
# ==========================================

blocks = []
steps = []

with open(folder / "kappa_profile.dat", "r") as f:
    for line in f:

        if line.startswith("#") or not line.strip():
            continue

        header = line.split()

        current_step = int(header[0])
        n_chunks = int(header[1])

        rows = [next(f) for _ in range(n_chunks)]
        data = np.loadtxt(rows)

        blocks.append(data)
        steps.append(current_step)

blocks = np.array(blocks)
steps = np.array(steps)

# 选择与能量统计区间对应的10组温度数据
steady = blocks[steps > 100000]

if steady.shape != (10, 20, 4):
    raise ValueError("请检查温度数据块数量和分层数量")

# ==========================================
# 4. 对温度进行时间平均
# ==========================================

# 将0~1的相对坐标转换为LJ长度
z = steady[0, :, 1] * Lz

# 计算平均温度
T = np.mean(steady[:, :, 3], axis=0)

# ==========================================
# 5. 拟合左右两侧温度梯度
# ==========================================

# 排除冷热源及其邻近区域
left = slice(2, 9)
right = slice(12, 19)

fit_left = linregress(z[left], T[left])
fit_right = linregress(z[right], T[right])

gradient_left = fit_left.slope
gradient_right = fit_right.slope

# 两侧温度梯度绝对值的平均
gradient = (
    abs(gradient_left) + abs(gradient_right)
) / 2

# ==========================================
# 6. 计算热导率
# ==========================================

if gradient == 0:
    raise ValueError("温度梯度为零，无法计算热导率")

kappa = J / gradient

print("=" * 45)
print("LJ 液体热导率计算结果")
print("=" * 45)

print(f"横截面积 A = {A:.6f}")
print(f"盒子长度 Lz = {Lz:.6f}")
print(f"能量交换速率 = {dQ_dt:.6f}")
print(f"热流密度 J = {J:.8f}")

print(f"左侧温度梯度 = {gradient_left:.8f}")
print(f"右侧温度梯度 = {gradient_right:.8f}")
print(f"平均梯度绝对值 = {gradient:.8f}")

print(f"能量拟合 R² = {fit_Q.rvalue**2:.5f}")
print(f"左侧拟合 R² = {fit_left.rvalue**2:.5f}")
print(f"右侧拟合 R² = {fit_right.rvalue**2:.5f}")

print("-" * 45)
print(f"热导率 kappa* = {kappa:.6f} (LJ units)")
print("=" * 45)

if gradient_left * gradient_right >= 0:
    print("警告：两侧梯度没有呈现相反方向，请检查稳态")

# ==========================================
# 7. 绘制拟合结果
# ==========================================

fig, ax = plt.subplots(1, 2, figsize=(13, 5))

# 左图：温度分布及拟合
ax[0].plot(z, T, "o-", color="steelblue",
           label="Average temperature")

ax[0].plot(
    z[left],
    fit_left.intercept + fit_left.slope * z[left],
    "r--", linewidth=2, label="Left fit"
)

ax[0].plot(
    z[right],
    fit_right.intercept + fit_right.slope * z[right],
    "g--", linewidth=2, label="Right fit"
)

ax[0].set_xlabel("Z position (LJ units)")
ax[0].set_ylabel("Temperature (LJ units)")
ax[0].set_title("Temperature gradient")
ax[0].legend()
ax[0].grid(alpha=0.3)

# 右图：累计能量及拟合
ax[1].plot(t, q, "o", label="Exchanged energy")

ax[1].plot(
    t,
    fit_Q.intercept + fit_Q.slope * t,
    "r--", label="Linear fit"
)

ax[1].set_xlabel("Time (LJ units)")
ax[1].set_ylabel("Cumulative energy (LJ units)")
ax[1].set_title("Energy transfer")
ax[1].legend()
ax[1].grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    folder / "kappa_result.png",
    dpi=300
)

plt.show()