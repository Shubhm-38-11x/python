# import matplotlib.pyplot as plt
# import numpy as np

# x = [1, 2, 3, 4]
# y = [10, 20, 25, 30]

# plt.plot(x, y)
# plt.title("Simple Line Plot")
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.show()
# import matplotlib.pyplot as plt
# import numpy as np 

# x = [1, 2, 3, 4, 5]
# y = [10, 12, 8, 14, 7]

# plt.plot(x, y, label='Data Line', color='blue', marker='o')

# plt.xlabel('X Axis')
# plt.ylabel('Y Axis')
# plt.title('Simple Line Plot Example')

# plt.grid(True)
# plt.legend()

# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# ypoints = np.array([1, 8, 1, 10, 4, 9])

# plt.plot(ypoints, 'o:r',ms="20",mec="k",color="k")
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# x = np.array([80, 85, 90, 95, 100, 105, 110, 115, 120, 125])
# y = np.array([242, 257, 263, 273, 280, 291, 300, 320, 310, 330])

# plt.plot(x, y)

# plt.xlabel("Average Pulse")
# plt.ylabel("Calorie Burnage")
# plt.title("Graph Data")
# font1 = {'family':'serif','color':'blue','size':20}
# plt.title("Graph Data", fontdict = font1)

# plt.grid(axis="x")

# plt.show()
# import matplotlib.pyplot as plt
# import numpy as np

# x = np.array([0, 1, 2, 3])
# y = np.array([38, 88, 18, 17])

# plt.subplot(2,2,1)
# plt.plot(x,y)
# plt.title("plot 1")

# x = np.array([0, 100, 200, 300])
# y = np.array([108, 200, 300, 400])

# plt.subplot(2,2,2)
# plt.plot(x,y)
# plt.title("plot 2 ")

# x = np.array([70, 1, 3, 32])
# y = np.array([34, 85, 17, 10])

# plt.subplot(2,2,3)
# plt.plot(x,y)
# plt.title("plot 3")

# x = np.array([0, 10, 20, 33])
# y = np.array([1, 2, 78, 48])

# plt.subplot(2,2,4)
# plt.plot(x,y)
# plt.title(" plot 4")

# plt.suptitle("My plots")
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# x = np.array([100, 200, 300, 406, 500])
# y = np.array([250, 300, 405, 605, 705])
# plt.scatter(x,y)
# plt.title("my data 1")

# x = np.array([0, 100, 200, 300, 400])
# y = np.array([150, 300, 400, 500, 760])
# plt.scatter(x,y)
# plt.title("my data 2")

# colors = np.array([10,20,30,40,50])
# sizes = np.array([20,50,100,200,500,])
# plt.scatter(x, y, c=colors,s=sizes)

# plt.colorbar()
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# x = np.array(["A", "B", "C", "D"])
# y = np.array([5, 18, 10, 11])

# plt.barh(x,y, height = 0.1)
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# x = np.random.normal(165, 10, 50)

# plt.hist(x)
# plt.show()