# 获取整个分子的信息
## 返回ASE的Symbols对象
![[Pasted image 20261224141536.png]]
作用：获取方法本身，尚未执行
运行结果：
![[Pasted image 20261224141648.png]]

## 返回Python列表![[Pasted image 20261224141727.png]]
作用：执行方法，返回坐标
![[Pasted image 20261224141758.png|211]]
这种写法能够更加直观地展示每个原子的元素种类以及排列顺序

## 获取原子序数
![[Pasted image 20261224142316.png]]
numbers：表示元素周期表中的原子序数（Atomic Number）

==🟡**需要区分的几个重点概念**==

| 概念   | 英文            | 含义               |
| ---- | ------------- | ---------------- |
| 原子索引 | Index         | 原子在数组中的位置        |
| 原子序数 | Atomic Number | 元素周期表中的编号        |
| 原子编号 | Atomic ID     | LAMMPS中用于标识原子的编号 |
| 原子类型 | Atom Type     | LAMMPS中人为定义的类型编号 |
也就是说，在抛光体系中，如果采用
atoms.numbers == 8 来选择氧原子，那么磨粒中的氧、水来源的氧过氧化氢来源的氧，都会被选中，因此在删除反应层是，需要结合多种判据进行筛选。

## 获取原子质量
![[Pasted image 20261224143345.png]]
get_masses()是获取所有原子质量的方法，单位为原子质量单位（u）
运行结果：
![[Pasted image 20261224143501.png|276]]

同时，也能计算整个水分子的总质量
![[Pasted image 20261224143708.png|373]]
sum()能对一组数字进行求和
![[Pasted image 20261224143720.png|502]]
运行结果：
![[Pasted image 20261224143746.png|374]]

## 获取所有原子的坐标
![[Pasted image 20261224143935.png|430]]
shape是Numpy数组的属性，用于查看数组的形状
运行结果：
![[Pasted image 20261224144037.png|127]]
	第一个3表示三行，有三个原子
	第二个3表示3列，即XYZ三个坐标分量

# 获取单个原子的信息
![[Pasted image 20261224144636.png]]
运行结果：
![[Pasted image 20261224144841.png]]

**这里需要注意单复数的问题**

| 获取的信息 | 整个体系            | 单个原子              |
| ----- | --------------- | ----------------- |
| 元素符号  | atoms.symbols   | atoms[0].symbol   |
| 原子序数  | atoms.numbers   | atoms[0].number   |
| 原子坐标  | atoms.positions | atoms[0].position |
| 原子质量  | atoms.masses    | atoms[0].mass     |
![[Pasted image 20261224145410.png|442]]
运行结果；
![[Pasted image 20261224145433.png|223]]
另外还有一种表示方法
![[Pasted image 20261224145738.png]]
规律：atoms.positions\[原子索引，坐标分量索引\]

## 复制原子结构
![[Pasted image 20261224151712.png]]

## 将分子整体平移
![[Pasted image 20261224151759.png]]
选取坐标数组的第三列，整体抬升6Å
