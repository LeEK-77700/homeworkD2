import numpy as np
import matplotlib.pyplot as plt


# 1.1 创建不同维度的数组
print("任务1: NumPy数组基础操作")
# 1D数组
arr_1d = np.array([1, 2, 3, 4, 5])
print("1D数组:", arr_1d)
# 2D数组
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print("2D数组:\n", arr_2d)
# 3D数组
arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("3D数组:\n", arr_3d)

# 1.2 索引、切片
print()
print("1D数组索引[2]:", arr_1d[2])          # 单个元素
print("1D数组切片[1:4]:", arr_1d[1:4])      # 切片
print("2D数组索引[1,2]:", arr_2d[1, 2])     # 第二行第三列
print("2D数组切片[:, 1:]:\n", arr_2d[:, 1:]) # 所有行，第二列起
print("3D数组索引[1,0,1]:", arr_3d[1, 0, 1]) # 第二组，第一行，第二列
print("3D数组切片[0:2, 0:1, :]:\n", arr_3d[0:2, 0:1, :])

# 1.3 形状变状
arr_transpose = arr_2d.T
print("转置(transpose):\n", arr_transpose)

# 1.4 矩阵基本运算
print()
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print("矩阵A:\n", A)
print("矩阵B:\n", B)
# 加法
print("A + B:\n", A + B)
# 乘法（元素级）
print("A * B:\n", A * B)
# 矩阵乘法
print("A @ B:\n", A @ B)
# 转置
print("A.T:\n", A.T)

# 1.5 生成随机数据并进行统计分析
print()
Rdata = np.random.randn(100)  # 100个标准正态分布随机数
print("随机数据前10个:", Rdata[:10])
print("均值:", np.mean(Rdata))
print("标准差:", np.std(Rdata))
print("最大值:", np.max(Rdata))
print("最小值:", np.min(Rdata))
print("中位数:", np.median(Rdata))