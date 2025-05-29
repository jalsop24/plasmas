from plasmas.engine import Engine
from plasmas.models import Particle
from plasmas.file_output import CsvOutput


def main():
    print("Hello from plasmas!")

    with open("output.csv", "w", newline="") as f:
        output = CsvOutput(f)
        particle = Particle(x=0.0, v=1.0)
        engine = Engine(particle=particle, output=output)

        n_steps = 10
        dt = 0.1
        engine.run(n_steps=n_steps, dt=dt)


if __name__ == "__main__":
    main()
