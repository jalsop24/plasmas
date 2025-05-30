from matplotlib import pyplot as plt

from plasmas.animation import animate, read_records

if __name__ == "__main__":
    animation = animate(records=read_records("./output/basic.csv"))
    plt.show()
