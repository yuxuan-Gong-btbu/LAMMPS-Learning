# 如何使用该ase.cluster模块构建具有常见晶型的金属纳米粒子
# 构建和优化纳米颗粒
# 练习：尝试ase.cluster.Octahedron()生成截角八面体
from ase.cluster import Octahedron
# 构建一个由 55 个原子组成的立方八面体银纳米粒子
atoms = Octahedron(
    'Ag',
    5,       # 完整八面体每条棱上包含 5 个原子
    cutoff=2        # 从八面体的每个顶点截去 2 层原子
)