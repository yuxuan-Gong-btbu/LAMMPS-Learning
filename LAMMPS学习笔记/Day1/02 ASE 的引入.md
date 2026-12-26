![[Pasted image 20261224115045.png]]
from：Python的关键字，表示“从···里面”
ase：安装好的Python工具包名称
	包含的内容有：
	[[#Atoms]]：原子结构
	build：建模工具
	io：文件读写工具
	visualize：可视化工具
	calculators：计算器
	neighborlist：邻居分析工具
import：导入

![[Pasted image 20261224120304.png]]
创建一个Cu原子
双引号“”表示这里是一个字符串
**只输入化学式，ASE不会自动为这些原子安排合理的分子几何结构**
	eg：atmos = Atoms("H2O")
	此时计算机只知道现在需要2个H原子和1个O原子，还不知道它们分别位于什么位置

![[Pasted image 20261224120745.png]]
运行结果：
![[Pasted image 20261224120804.png]]
PBC：Periodic Boundary Conditions，[[#周期性边界条件]]
	False表示关闭
	表示目前创建的是一个没有开启周期性边界的单独铜原子

![[Pasted image 20261224121557.png]]
运行结果：
![[Pasted image 20261224121726.png|159]]表示：X坐标（0.0），Y坐标（0.0），Z坐标（0.0）
ASE中的原子位置通常以埃（Å）为单位
$$
1\,\text{Å} = 10^{-10}\,\text{m} = 0.1\,\text{nm}
$$
有两层方括号？
ASE使用一个二维数组保存所有原子的坐标，每一行代表一个原子，每一列代表一个坐标方向












## Atoms
ASE中用来表示原子结构的一个类（Class）
可以用来描述：
	一个铜原子
	一个水分子
	一个金属晶体
	一块二氧化硅磨粒
也就是说，一个Atoms对象里面可以保存大量的信息
Atoms对象：
	元素种类
	原子数量
	原子坐标
	原子质量
	原子速度信息
	模拟盒子
	周期性边界条件
	计算器

## 周期性边界条件

| ASE                       | 含义        | LAMMPS对应的周期性设置 |
| ------------------------- | --------- | -------------- |
| pbc = True                | 三个方向周期性   | p p p          |
| pbc = False               | 三个方向非周期性  | f f f          |
| pbc = [True, Ture, False] | XY周期，Z非周期 | p p f          |
