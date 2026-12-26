from ase.io import read
from pathlib import Path
from ase import Atoms
import numpy as np

root = Path(__file__).resolve().parents[3]
source = root / "03 5轮抛光" / "01 运行输出" / "down1.data"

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

system = read(
    source,
    format="lammps-data",
    atom_style="full",
    units="real",
    Z_of_type=elements,
    read_image_flags=False,
    sort_by_id=False
)

system.pbc = [True, True, False]

types = system.arrays["type"]
mols = system.arrays["mol-id"]
ids = system.arrays["id"]

co_mask = types == 7
co = system[co_mask]
z = co.positions[:, 2]
fixed_mask = (-30.0 <= z) & (z <= -26.0)
co_fixed = co[fixed_mask]
co_unfixed = co[~fixed_mask]

water_mol_ids = np.unique(mols[types == 2])
water_mask = np.isin(mols, water_mol_ids)
water = system[water_mask]
water_H_mask = water_mask & (types == 4)
water_H = system[water_H_mask]
water_O_mask = water_mask & (types == 2)
water_O = system[water_O_mask]
con_water = len(water)

h2o2_mol_ids = np.unique(mols[types == 10])
h2o2_mask = np.isin(mols, h2o2_mol_ids)
h2o2 = system[h2o2_mask]
h2o1_o_mask = h2o2_mask & (types == 10)
h2o2_o = system[h2o1_o_mask]
h2o2_h_mask = h2o2_mask & (types == 4)
h2o2_h = system[h2o2_h_mask]
con_h2o2_1 = len(h2o2)


print("原子总数:", len(system))
print("模拟盒子尺寸:", system.cell)
print("化学式:", system.get_chemical_formula())


print("Co原子总数:", len(co))
print("固定层 Co 原子总数:", len(co_fixed))
print("固定层以外的 Co 原子总数:", len(co_unfixed))
print("水来源H原子总数:", len(water_H))
print("过氧化氢来源H原子总数:", len(h2o2_h))


o_221_mask = (mols == 221) & (types == 10)
o_221 = system[o_221_mask]
print(o_221.arrays["id"])
print(o_221.positions)
if o_221.get_distance(0,1) <= 1.8:
    print("仍然相邻")
else:
    print("不相邻")

o_221_mask = (mols == 217) & (types == 10)
o_221 = system[o_221_mask]
print(o_221.arrays["id"])
print(o_221.positions)
if o_221.get_distance(0,1) <= 1.8:
    print("仍然相邻")
else:
    print("不相邻")

