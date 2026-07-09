import numpy as np
import matplotlib.pyplot as plt

# 模拟股票价格数据
np.random.seed(42)
prices=100+np.cumsum(np.random.randn(100, 5),axis=0)
print("价格数据形状:",prices.shape)
print("前3天价格:\n",prices[:3])
print("最后3天价格:\n",prices[-3:])

# 计算收益率
r=(prices[1:]-prices[:-1])/prices[:-1]
l=np.log(prices[1:]/prices[:-1])
print("\n收益率形状:",r.shape)
print("第一只股票平均日收益率:",np.mean(r[:, 0]))
print("第一只股票收益率标准差:",np.std(r[:, 0]))

# 计算移动平均线（20日）
s=np.zeros_like(prices)
for i in range(20,100):
    s[i] = np.mean(prices[i-20:i],axis=0)
print("\n20日移动平均线（最后一天）:",s[-1, 0])
print("20日移动平均线（第30天）:",s[30, 0])

# 计算协方差矩阵
c= np.cov(l,rowvar=False)
print("\n协方差矩阵:\n",c)
print("方差:",np.diag(c))
print("协方差最大值:",np.max(c[np.eye(5)==0]))

# 画图
plt.figure(figsize=(12,8))

# 图1：价格走势
plt.subplot(2,2,1)
for i in range(5):
    plt.plot(prices[:,i])
plt.title('价格走势')
plt.xlabel('日期')
plt.ylabel('价格')

# 图2：价格与均线
plt.subplot(2,2,2)
plt.plot(prices[:,0], label='价格')
plt.plot(s[:, 0], '--', label='均线')
plt.title('价格与均线')
plt.xlabel('日期')
plt.ylabel('价格')
plt.legend()

# 图3：收益率分布
plt.subplot(2,2,3)
plt.hist(l[:,0], bins=20)
plt.title('收益率分布')
plt.xlabel('收益率')
plt.ylabel('频率')

# 图4：协方差矩阵
plt.subplot(2,2,4)
plt.imshow(c,cmap='coolwarm')
plt.colorbar()
plt.title('协方差矩阵')
plt.xticks(range(5), ['S1','S2','S3','S4','S5'])
plt.yticks(range(5), ['S1','S2','S3','S4','S5'])
