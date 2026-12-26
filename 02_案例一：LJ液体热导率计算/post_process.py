import numpy as np              # 数值计算库（处理数组、矩阵）
import matplotlib.pyplot as plt  # 画图库
from scipy.stats import linregress  # 线性回归（拟合直线）

# 读取 LAMMPS 输出的温度分布文件
# skiprows=4 跳过文件开头的 4 行说明文字
data = np.loadtxt("temp_profile.dat", skiprows=9466 ,max_rows=497)
z = data[:, 1]       # 第 2 列：沿 z 方向的位置坐标
T = data[:, 3]       # 第 4 列：对应位置的平均温度

# 对线性区域（第 5~15 个数据点）做直线拟合
# slope 就是温度梯度 dT/dz
slope, intercept, r, p, se = linregress(z[5:15], T[5:15])
print(f"温度梯度 dT/dz = {slope:.4f}")
# 结合热流 J，由 Fourier 定律可得热导率: κ = J / |dT/dz|

# 画温度分布图
plt.plot(z, T, 'o-')            # 'o-' 表示用圆点+连线
plt.xlabel("z (reduced units)")  # x 轴标签
plt.ylabel("T (reduced units)")  # y 轴标签
plt.title("Temperature Profile (NEMD)")
plt.savefig("temp_profile.png", dpi=150)  # 保存为图片
plt.show()                       # 在屏幕上显示