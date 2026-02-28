import click
from matplotlib import pyplot as plt

from pathlib import Path

from plasmas.animation import animate, read_records
from plasmas.loader import read_config_from_json
from plasmas.outputs import CsvOutput

group = click.Group()


@group.command()
@click.option(
    "--config-path",
    type=click.Path(exists=True, dir_okay=False),
    help="Path to the configuration file.",
)
@click.option(
    "--output",
    type=click.Path(exists=False, writable=True, dir_okay=False),
    default=None,
    help="Path to the output CSV file.",
)
def simulate(config_path: str, output: str | None):
    simulation = read_config_from_json(Path(config_path))
    click.echo(f"Running simulation: {simulation}")

    if output is None:
        output_path = Path("output") / f"{simulation.engine_type.value}_data.csv"
    else:
        output_path = Path(output)

    with open(output_path, "w", newline="") as f:
        csv_output = CsvOutput(f)

        simulation.engine.run(csv_output)


@group.command(name="animation")
@click.option(
    "--input",
    type=click.Path(exists=False, writable=True, dir_okay=False),
    default="output/data.csv",
    help="Path to the simulation data CSV file.",
)
def show_animation(input: str) -> None:
    fields, records = read_records(input)
    _ = animate(
        fields=fields,
        records=records,
        idx=1,
    )
    plt.show()
