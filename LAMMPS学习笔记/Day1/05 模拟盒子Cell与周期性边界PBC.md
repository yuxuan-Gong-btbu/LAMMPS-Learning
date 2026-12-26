## Cell和PBC的概念
Cell
	含义：模拟盒子的大小和形状
	LAMMPS对应内容：region、盒子边界
PBC
	含义：周期性边界条件
	LAMPPS对应内容：boundary

## 创建模拟盒子
![[Pasted image 20261224152616.png|279]]
### 设置模拟盒子
![[Pasted image 20261224152649.png]]
创建一个XYZ三个方向均为10Å的立方体模拟盒子
### 设置周期性边界
![[Pasted image 20261224152732.png]]
三个方向均开启周期性边界，可以简写为“pbc=True”
### 获取模拟盒子信息
![[Pasted image 20261224152859.png]]
运行结果：
![[Pasted image 20261224152917.png]]
### 获取周期性边界信息
![[Pasted image 20261224152939.png]]
运行结果：
![[Pasted image 20261224152953.png|314]]
### 获取模拟盒子的体积
![[Pasted image 20261224153022.png]]
运行结果：
![[Pasted image 20261224153042.png]]
$$
V = 10 \times 10 \times 10 = 1000\ \text{Å}^3
$$

## 开启周期性边界的作用
将某一方向上的首位两端进行相互连接
**最小镜像约定（Minimum Image Convebtion，MIC）**
	![[Pasted image 20261224153657.png|451]]
	运行结果：
	![[Pasted image 20261224153710.png|355]]
	**注意：即使设置了‘pbc=True’，‘get_distance()’默认也不会自动启用MIC**

## 修改盒子大小的同时按比例缩放原子坐标
![[Pasted image 20261224153947.png]]
