from ase.build import bulk
from ase.io import write,read

model0 = bulk("Cu", "fcc", a=3.6, cubic=True)
model1 = model0.repeat((8, 8, 4))
model1.pbc = [True, True, False]
model1.positions[:, 2] += 5
Lx, Ly, Lz = model1.cell.lengths()
model1.set_cell([Lx, Ly, Lz + 10], scale_atoms=False)

write(
    "Cu_substrate.data",
    model1,
    format="lammps-data",
    atom_style="atomic",
    masses=True,
    units="metal"
)

model2 = read(
"Cu_substrate.data",
        format="lammps-data",
        atom_style="atomic",
        units="metal"
        )

print("原子总数:", len(model1))
print("盒子尺寸:", model1.cell)
print("体积:", model1.cell.volume)
print("周期性条件:", model1.pbc)
print("第一个原子的坐标:", model1.positions[0])
print("最后一个原子的坐标:", model1.positions[len(model1)-1])

model2.set_pbc(model1.pbc)
print(model2.pbc)


