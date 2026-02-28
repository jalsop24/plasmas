import csv

from matplotlib import animation
from matplotlib import pyplot as plt
import numpy as np


def animate(
    fields: list[str],
    records: list[list[float]],
    idx: int = 1,
) -> animation.FuncAnimation:
    fig, ax = plt.subplots()

    t = np.array([record[0] for record in records])
    x = np.array([record[idx] for record in records])

    x_max = max(x)
    x_min = min(x)

    print(f"{x_min = }, {x_max = }")

    scat = ax.scatter(t[0], x[0], c="b", s=2, label=f"{fields[idx]}_0 = {x[0]}")

    delta = 0.1 * (x_max - x_min)
    ax.set(
        xlim=[0, max(t)],
        ylim=[x_min - delta, x_max + delta],
        xlabel="t",
        ylabel=fields[idx],
    )
    ax.legend()

    def update(frame: int) -> tuple:
        # for each frame, update the data stored on each artist.
        _x = t[:frame]
        _y = x[:frame]

        # update the scatter plot:
        data = np.stack([_x, _y]).T
        scat.set_offsets(data)

        return (scat,)

    dt = t[1] - t[0]

    return animation.FuncAnimation(
        fig=fig,
        func=update,
        frames=len(records),
        interval=1000 * dt,
    )


def read_records(file_path: str) -> tuple[list[str], list[list[float]]]:
    records = []
    with open(file_path, "r", newline="", encoding="utf8") as f:
        reader = csv.reader(f)
        headers = next(reader)
        print(headers)

        for row in reader:
            fields = map(float, row)
            records.append(list(fields))

    return (headers, records)
