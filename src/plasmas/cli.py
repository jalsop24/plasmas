import click
from matplotlib import pyplot as plt

from pathlib import Path

from plasmas.animation import animate, read_records
from plasmas.loader import read_config_from_json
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
    engine = read_config_from_json(Path(config_path))
    click.echo(f"Running simulation with config: {engine}")

    with open(output, "w", newline="") as f:
        csv_output = CsvOutput(f)

        engine.run(csv_output)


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
