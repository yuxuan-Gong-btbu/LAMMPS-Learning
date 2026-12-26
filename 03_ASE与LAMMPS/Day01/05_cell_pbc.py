from ase import Atoms

atoms = Atoms(
    "Cu2",
    positions=[
        [1, 5, 5],
        [9, 5, 5]
    ],
    cell=[10, 10, 10],
    pbc=[True, True, True]
)

print(atoms.cell)
print(atoms.pbc)
print(atoms.get_volume())

d1 = atoms.get_distance(0, 1)
d2 = atoms.get_distance(0, 1, mic=True)

print("普通距离", d1)
print("最小镜像距离", d2)

atoms.set_cell([20, 20, 30], scale_atoms=True)

# 综合练习
print("==========综合练习==========")
atoms1 = Atoms(
    "Co2",
    positions=[
        [1, 5, 1],
        [9, 5, 9]
    ],
    cell=[10, 10, 10],
    pbc=[True, True, False]
)

print("模拟盒子的体积：", atoms1.get_volume())
print("不考虑周期性的原子间距离：", atoms1.get_distance(0, 1))
print("使用 mic=True 的原子间距离:", atoms1.get_distance(0, 1, mic=True))

atoms1.set_pbc([True, True, True])

print("将三个方向全部修改为周期性后，再次使用 mic=True 计算距离:", atoms1.get_distance(0, 1, mic=True))