import numpy as np
import matplotlib.pyplot as plt

def plot_sigmoid():
    x = np.linspace(-20, 20, 200)
    y = 1/(1+np.exp(-x))

    plt.plot(x, y)
    plt.xlabel('input')
    plt.ylabel('output')
    plt.title('Sigmpoid Activation')
    plt.grid(True)
    plt.show()

plot_sigmoid()