import numpy as np
import matplotlib.pyplot as plt

# 读取温度分布文件
with open("temp_profile.dat", "r") as f:
    lines = f.readlines()

# 存储各时间段的数据
blocks = []
steps = []

i = 0

while i < len(lines):
    line = lines[i].strip()

    # 跳过注释和空行
    if not line or line.startswith("#"):
        i += 1
        continue

    parts = line.split()

    # 读取每个时间段的表头
    if len(parts) == 3:
        step = int(parts[0])
        n_chunks = int(parts[1])

        rows = lines[i + 1:i + 1 + n_chunks]

        # 忽略尚未写完的数据块
        if len(rows) < n_chunks:
            break

        data = np.loadtxt(rows, ndmin=2)

        if data.shape != (n_chunks, 4):
            raise ValueError(f"时间步 {step} 的数据格式异常")

        blocks.append(data)
        steps.append(step)

        i += n_chunks + 1
    else:
        raise ValueError(f"文件第 {i + 1} 行格式异常")

if not blocks:
    raise ValueError("没有读取到完整的温度数据")

# 提取最后一个完整时间段
data = blocks[-1]

z = data[:, 1]   # z方向的位置
T = data[:, 3]   # 对应的温度

# 输出基本信息
print("读取的数据块数量：", len(blocks))
print("最后一个时间步：", steps[-1])
print("温度分层数量：", len(z))
print("最高温度：", np.max(T))
print("最低温度：", np.min(T))

# 绘制温度分布图
plt.figure(figsize=(10, 6))

plt.plot(z, T, "o-", markersize=3, linewidth=1)

plt.xlabel("Z Position (LJ units)")
plt.ylabel("Temperature (LJ units)")
plt.title("Temperature Profile (NEMD)")
plt.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("temp_profile.png", dpi=300)

# 绘制温度分布云图
plt.figure(figsize=(5, 8))

# 将一维温度数据沿水平方向展开
temperature_map = np.tile(T[:, None], (1, 100))

plt.imshow(
    temperature_map,
    origin="lower",
    aspect="auto",
    extent=[0, 1, z.min(), z.max()],
    cmap="jet",
    interpolation="bilinear"
)

plt.colorbar(label="Temperature (LJ units)")
plt.ylabel("Z Position (LJ units)")
plt.xticks([])
plt.title("Temperature Distribution")

plt.tight_layout()
plt.savefig("temperature_map.png", dpi=300)
plt.show()

plt.show()

# ==========================================
# 将平均温度映射到三维原子模型
# ==========================================

from pathlib import Path
import numpy as np

# 1. 设置文件路径
folder = Path(__file__).resolve().parent

input_file = folder / "dump.lammpstrj"
output_file = folder / "dump_temperature.lammpstrj"

# 2. 读取原始轨迹文件的最后一帧
with open(input_file, "r") as f:
    last_frame = f.read().rsplit("ITEM: TIMESTEP", 1)[-1]

lines = ("ITEM: TIMESTEP" + last_frame).splitlines()

# 3. 获取模拟步数和原子数量
timestep = int(lines[1])
n_atoms = int(lines[3])

print("当前模拟步数：", timestep)
print("原子总数：", n_atoms)

# 4. 获取原子数据的列名
columns = lines[8].split()[2:]

# 找到 Z 坐标所在的列
z_index = columns.index("z")

# 检查温度数据
assert len(z) == len(T)
assert np.all(np.diff(z) > 0)
assert np.all(np.isfinite(T))

# 5. 计算相邻温度分层的分界位置
boundaries = (z[:-1] + z[1:]) / 2

# 6. 获取原子数据
atom_lines = lines[9:9 + n_atoms]

if len(atom_lines) != n_atoms:
    raise ValueError("最后一帧原子数据不完整")

# 7. 写入新的轨迹文件
with open(output_file, "w") as f:

    # 保留原始文件头
    for line in lines[:8]:
        f.write(line + "\n")

    # 增加新的温度属性
    f.write(lines[8] + " LayerTemp\n")

    # 逐个原子匹配温度
    for line in atom_lines:

        values = line.split()

        # 提取原子的 Z 坐标
        atom_z = float(values[z_index])

        # 找到原子对应的温度分层
        index = np.searchsorted(boundaries, atom_z)

        # 获取该层的平均温度
        atom_temperature = T[index]

        # 保存原始数据和新增温度
        f.write(line + f" {atom_temperature:.6f}\n")

print("温度映射完成！")
print("最低温度：", np.min(T))
print("最高温度：", np.max(T))
print("输出文件：", output_file)