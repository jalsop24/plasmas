import csv

from matplotlib import animation
from matplotlib import pyplot as plt
import numpy as np

from plasmas.particle.models import Particle, Record


def animate(records: list[Record]) -> animation.FuncAnimation:
    fig, ax = plt.subplots()

    t = np.array([record.t for record in records])
    x = np.array([record.particle.x for record in records])
    x_max = max(abs(min(x)), abs(max(x))) * 1.1
    v0 = records[0].particle.v

    scat = ax.scatter(t[0], x[0], c="b", s=2, label=f"v0 = {v0} m/s\nx0 = {x[0]} m")

    ax.set(
        xlim=[0, max(t)],
        ylim=[-x_max, x_max],
        xlabel="t",
        ylabel="x",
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


def read_records(file_path: str) -> list[Record]:
    records = []
    with open(file_path, "r", newline="", encoding="utf8") as f:
        reader = csv.reader(f)
        for row in reader:
            t, x, v, energy = map(float, row)
            records.append(
                Record(t=t, particle=Particle(x=x, v=v), total_energy=energy)
            )

    return records
