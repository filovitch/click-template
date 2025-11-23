import click
import logging

logger = logging.getLogger(__name__)


@click.command()
@click.argument("name")
def hello(name):
    "Command to say hello"
    logger.info("Info log")
    logger.debug("Debug log")
    logger.critical("Critical message")
    click.echo(f"Hello {name}")
