from ase.build import bulk
from ase.io import read, write


atoms = bulk("Cu", "fcc", a=3.6, cubic=True)

print(atoms)
print(atoms.positions)
print(atoms.cell)
print(len(atoms))

print("扩胞")
supercell = atoms.repeat((3, 3, 3))

print(supercell.cell)
print(len(supercell))
print(supercell.pbc)

# 综合练习
print("==========综合练习==========")
model0 = bulk("Cu", "fcc", a=3.6, cubic=True)
model1 = model0.repeat((10, 10, 5))
model1.pbc = (True, True, False)

print("扩胞前的原子数量:", len(model0))
print("扩胞后的原子数量:", len(model1))
print("扩胞后的模拟盒子尺寸:", model1.cell)
print("扩胞后的模拟盒子体积:", model1.cell.volume)
print("周期性边界条件:", model1.pbc)
print("所有原子坐标数组的形状:")
print("扩胞前:", model0.positions.shape)
print("扩胞后:", model1.positions.shape)


# 导出LAMMPS.data文件
write(
    "Cu_10x10x5.data",  # 输出文件名称
    model1,                     # 需要导出的原子结构对象
    format="lammps-data",       # 指定为 LAMMPS.data 格式
    atom_style="atomic",        # 使用简单原子数据格式
    masses=True,                # 将原子质量写入文件
    units="metal"               # 使用 LAMMPS metal 单位制
)

model2 = read(
    "Cu_10x10x5.data",
    format="lammps-data",
    atom_style="atomic",
    units="metal"
)

print(model2)
print(model2.cell)
print(len(model2))
print(model2.pbc)

