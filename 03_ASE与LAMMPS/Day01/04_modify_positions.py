from ase import Atoms

atoms = Atoms(
    "OH2",
    positions=[
        [0, 0, 0],
        [0.96, 0, 0],
        [-0.24, 0.96, 0]
    ]
)

water = atoms.copy()    # 复制整个原子结构
water.positions[2, 1] = 0.93    # 修正第二个氢原子的Y坐标

water.positions[:, 2] += 6  # 整体沿Z轴平移6 Å

print(atoms.positions)
print(water.positions)

# 检查键长和键角
print(water.get_distance(0, 1))
print(water.get_distance(0, 2))
print(water.get_angle(1, 0, 2))