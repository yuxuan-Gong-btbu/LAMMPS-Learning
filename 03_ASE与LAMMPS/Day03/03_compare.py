from ase.io import read
from pathlib import Path
from ase import Atoms
import numpy as np

root = Path(__file__).resolve().parents[3]
source2 = root / "03 5轮抛光" / "01 运行输出" / "down1.data"
source1 = root / "03 5轮抛光" / "00 原始输入" / "SiO2-hh_mol.data"

elements = {
    1: 6,
    2: 8,
    3: 7,
    4: 1,
    5: 8,
    6: 14,
    7: 27,
    8: 8,
    9: 1,
    10: 8
}

system1 = read(
    source1,
    format="lammps-data",
    atom_style="full",
    units="real",
    Z_of_type=elements,
    read_image_flags=False,
    sort_by_id=False
)

system2 = read(
    source2,
    format="lammps-data",
    atom_style="full",
    units="real",
    Z_of_type=elements,
    read_image_flags=False,
    sort_by_id=False
)

system1.pbc = [True, True, False]
system2.pbc = [True, True, False]

types1 = system1.arrays["type"]
types2 = system2.arrays["type"]
mols1 = system1.arrays["mol-id"]
mols2 = system2.arrays["mol-id"]
id1 = system1.arrays["id"]
id2 = system2.arrays["id"]

con_sio2_1 = ((types1 == 5 ) | (types1 == 6)).sum()
con_sio2_2 = ((types2 == 5 ) | (types2 == 6)).sum()

sio2_mol_ids1 = np.unique(mols1[types1 == 5])
sio2_mol_ids2 = np.unique(mols2[types2 == 5])
sio2_mask1 = np.isin(mols1, sio2_mol_ids1)
sio2_mask2 = np.isin(mols2, sio2_mol_ids2)
sio2_1 = system1[sio2_mask1]
sio2_2 = system2[sio2_mask2]

water_mol_ids1 = np.unique(mols1[types1 == 2])
water_mol_ids2 = np.unique(mols2[types2 == 2])
water_mask1 = np.isin(mols1, water_mol_ids1)
water_mask2 = np.isin(mols2, water_mol_ids2)
water1 = system1[water_mask1]   # 此时 water1 已经包含水分子中的全部原子
water2 = system2[water_mask2]
water_H_mask1 = water_mask1 & (types1 == 4)
water_H_mask2 = water_mask2 & (types2 == 4)
water_H1 = system1[water_H_mask1]
water_H2 = system2[water_H_mask2]
con_water1 = len(water1)
con_water2 = len(water2)

h2o2_mol_ids1 = np.unique(mols1[types1 == 10])
h2o2_mol_ids2 = np.unique(mols2[types2 == 10])
h2o2_mask1 = np.isin(mols1, h2o2_mol_ids1)
h2o2_mask2 = np.isin(mols2, h2o2_mol_ids2)
h2o1_o_mask1 = h2o2_mask1 & (types1 == 10)
h2o1_o_mask2 = h2o2_mask2 & (types2 == 10)
h2o2_o1 = system1[h2o1_o_mask1]
h2o2_o2 = system2[h2o1_o_mask2]
h2o2_h_mask1 = h2o2_mask1 & (types1 == 4)
h2o2_h_mask2 = h2o2_mask2 & (types2 == 4)
h2o2_h1 = system1[h2o2_h_mask1]
h2o2_h2 = system2[h2o2_h_mask2]
con_h2o2_1 = len(h2o2_h1 + h2o2_o1)
con_h2o2_2 = len(h2o2_h2 + h2o2_o2)

z1 = sio2_1.positions[:, 2]
z2 = sio2_2.positions[:, 2]



print("下压前原子总数:", len(system1))
print("下压后原子总数:", len(system2))
print("下压前模拟盒子尺寸:", system1.cell)
print("下压后模拟盒子尺寸:", system2.cell)
print("下压前体系化学式:", system1.get_chemical_formula())
print("下压后体系化学式:", system2.get_chemical_formula())
print("下压前Co原子数量:", (types1 == 7).sum())
print("下压后Co原子数量:", (types2 == 7).sum())
print("下压前磨粒原子数量:", con_sio2_1)
print("下压后磨粒原子数量:", con_sio2_2)
print("下压前溶液原子数量:", con_water1 + con_h2o2_1)
print("下压后溶液原子数量:", con_water2 + con_h2o2_2)
print("下压前磨粒原子的平均 Z 坐标:", z1.mean())
print("下压后磨粒原子的平均 Z 坐标:", z2.mean())
print("下压前前五个原子的 ID:", id1[:5])
print("下压后前五个原子的 ID:", id2[:5])
print("磨粒平均Z坐标变化量:", z2.mean() - z1.mean())
