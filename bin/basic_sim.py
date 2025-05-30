import click

from plasmas.engine import Engine
from plasmas.outputs import CsvOutput
from plasmas.config import read_config


@click.command()
@click.option(
    "--config-path",
    type=click.Path(exists=True, dir_okay=False),
    help="Path to the configuration file.",
)
@click.option(
    "--output",
    type=click.Path(exists=False, writable=True, dir_okay=False),
    default="output.csv",
    help="Path to the output CSV file.",
)
def main(config_path: str, output: str):
    config = read_config(config_path)
    print(f"Running simulation with config: {config}")

    with open(output, "w", newline="") as f:
        csv_output = CsvOutput(f)

        engine = Engine(
            particle=config.particle,
            potential=config.potential,
            output=csv_output,
        )

        engine.run(
            n_steps=config.n_steps,
            dt=config.dt,
        )


if __name__ == "__main__":
    main()
