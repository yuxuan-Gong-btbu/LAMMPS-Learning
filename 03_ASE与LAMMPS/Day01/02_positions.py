from ase import Atoms

atoms = Atoms(
"H2O",
        positions=[
            [0.96, 0, 0],
            [-0.24, 0.93, 0],
            [0, 0, 0]
        ]
    )

# 计算水分子的键长
distanceH1_H2 = atoms.get_distance(0, 1) # 计算原子间距离
distanceH2_O = atoms.get_distance(1, 2)
distanceH1_O = atoms.get_distance(0, 2)

print(atoms)
print(len(atoms))
print(atoms.positions)
print("distanceH1_H2 =",distanceH1_H2)
print("distanceH2_O =",distanceH2_O)
print("distanceH1_O =",distanceH1_O)

# 计算水分子的键角
angle = atoms.get_angle(0, 2, 1)

print("H-O-H的键角为：",angle,"°")



