import numpy as np
import matplotlib.colors as col
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.pyplot as plt

class graph:
    def cosineGraph3D():
        fig = plt.figure(figsize=(16, 10))
        z = np.linspace(0,15,1000)
        x = np.sin(z)
        y = np.cos(z)
        ax = fig.add_subplot(projection='3d')
        ax.plot3D(x, y, z, 'grey')
        z = 15 * np.random.random(100)
        x = np.sin(z) + 0.1 * np.random.random(100)
        y = np.cos(z) + 0.1 * np.random.random(100)
        
        ax.scatter3D(x,y,z, c=z , cmap='Greens')
        plt.show()
    
    def contour3DGraph():
        fig = plt.figure(figsize=(16, 10))
        x = np.linspace(-6,6,30)
        y = np.linspace(-6,6,30)
        def f(x,y):
            return np.sin(np.sin(np.sqrt(x**2 + y**2)))
        x, y = np.meshgrid(x, y)
        z = f(x, y)
        ax = fig.add_subplot(projection='3d')
        ax.contour3D(x,y,z,120,cmap='viridis')
        ax.set_title('Contour3D')
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.set_zlabel('z')
        plt.show()
        
graph.contour3DGraph()