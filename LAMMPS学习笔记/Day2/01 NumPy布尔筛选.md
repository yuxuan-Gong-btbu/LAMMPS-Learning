![[Pasted image 20261225134230.png|273]]
处理文件路径
![[Pasted image 20261225134254.png]]`__file__`：当前Python脚本的文件路径
`Path()`：将路径转换成路径对象
`.resolve()`：获取绝对路径
`.parent()`：返回上一层文件夹
`/ "Day01"`：拼接文件夹/文件
因此可以⬇️直接读取文件
![[Pasted image 20261225135130.png|351]]

使用NumPy方法进行最值与平均值的比较
![[Pasted image 20261225135446.png|618]]


## 布尔掩码
概念：由`True`和`False`组成的数组
`a = np.array([1, 3, 5, 7, 9])
`mask = a > 5`
`print(mask)`

输出：
`[False False False True True]`
