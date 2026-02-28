import click
from matplotlib import pyplot as plt

from plasmas.animation import animate, read_records
from plasmas.config import read_config_from_json
from plasmas.engine import Engine
from plasmas.outputs import CsvOutput


@click.group()
def group() -> None: ...


@group.command()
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
def simulate(config_path: str, output: str):
    config = read_config_from_json(config_path)
    click.echo(f"Running simulation with config: {config}")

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


@group.command(name="animation")
@click.option(
    "--input",
    type=click.Path(exists=False, writable=True, dir_okay=False),
    default="output.csv",
    help="Path to the simulation data CSV file.",
)
def show_animation(input: str) -> None:
    _ = animate(records=read_records(input))
    plt.show()
