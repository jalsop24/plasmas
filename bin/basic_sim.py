from plasmas.engine import Engine
from plasmas.models import Particle
from plasmas.file_output import CsvOutput
from plasmas.potentials import SpringPotential

OUTPUT_PATH = "./output/basic.csv"


def main():
    print("Hello from plasmas!")

    with open(OUTPUT_PATH, "w", newline="") as f:
        output = CsvOutput(f)
        particle = Particle(x=0.0, v=1.0)
        engine = Engine(
            particle=particle,
            potential=SpringPotential(),
            output=output,
        )

        n_steps = 1000
        dt = 0.01
        engine.run(n_steps=n_steps, dt=dt)


if __name__ == "__main__":
    main()
