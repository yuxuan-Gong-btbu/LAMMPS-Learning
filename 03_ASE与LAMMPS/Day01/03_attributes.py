from ase import Atoms

atoms = Atoms(
    "OH2",
    positions=[
        [0, 0, 0],
        [0.96, 0, 0],
        [-0.24, 0.93, 0]
    ]
)

print(atoms.symbols)
print(atoms.get_chemical_symbols())
print(atoms.numbers)

mass = atoms.get_masses()
total_mass = sum(mass)

print(atoms.get_masses())
print("一个水分子的质量为：", total_mass, "u")
print(atoms.positions.shape)

print(atoms[0])             # 通过索引获取单个原子
print(atoms[1])
print(atoms[2])
print(atoms[0].symbol)      # 获取单个原子的元素符号
print(atoms[1].symbol)
print(atoms[2].symbol)
print(atoms[0].position)    # 获取单个原子的坐标
print(atoms[1].position)
print(atoms[2].position)

# 假设只想获取第二个氢原子的X坐标
print(atoms[2].x)

                                # 也就是第二个氢原子的Y坐标
print(atoms.positions[2, 0])    # 表示获取索引为2的原子、索引为1的坐标分量
print(atoms.positions[2, 1])
print(atoms.positions[2, 2])

# 练习1
print("============练习1============")
print(len(atoms))
print(atoms.get_chemical_symbols())
print(atoms.numbers)
print(atoms.get_masses())
print(total_mass)
print(atoms.positions)
print(atoms.positions.shape)

# 练习2
print("============练习2============")
print(atoms[2].symbol)
print(atoms[2].number)
print(atoms[2].mass)
print(atoms[2].position)
print(atoms[2].x)
print(atoms[2].y)
print(atoms[2].z)