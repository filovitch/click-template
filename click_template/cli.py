import logging
import os

import click

from click_template.commands import hello
from click_template.config import Config
from click_template.log import init_logging

logger = logging.getLogger(__name__)


@click.group()
@click.option(
    "--config",
    "-c",
    type=click.Path(
        exists=True, file_okay=True, readable=True, writable=True, resolve_path=True
    ),
    help="Specify a custom config file location.",
)
@click.option(
    "--verbose",
    "-v",
    is_flag=True,
    default=False,
    help="Enable verbose output for debugging purposes.",
)
@click.pass_context
@click.version_option()
def cli(ctx, config, verbose):
    "Command tools to manage easily frequent tasks"
    init_logging(debug=verbose)

    if ctx.invoked_subcommand == "init-config":
        return  # Skip initializing config file

    try:
        if config:
            conf = Config.from_file(config)
        else:
            conf = Config.discover()
    except ValueError as e:
        if "Error in config file." in str(e):
            click.echo("✗ Please correct the errors mentioned above an run it again.")
        else:
            click.echo(
                "✗ Config file not found or not readable. You may want to run click-template init-config"
            )
        raise click.Abort()

    ctx.default_map = conf.build_default_map()
    ctx.obj = {"conf": conf}


@cli.command("init-config")
def init_config():
    """Quickstart wizard for setting up mailjet-tools."""
    click.echo()
    cfgfile = click.prompt(
        "Config file path",
        os.path.join(Config.config_dir, Config.config_name),
        type=click.Path(readable=True, writable=True, file_okay=True),
    )
    cfgfile = os.path.expanduser(cfgfile)
    if os.path.isfile(cfgfile):
        click.confirm("➤ '{0}' already exists. Overwrite?".format(cfgfile), abort=True)

    name = click.prompt("Username", default=os.environ.get("USER", ""))

    conf = Config.create_config(cfgfile, name)

    click.echo()
    click.echo(
        "Config file created at '{0}'.".format(click.format_filename(conf.config_file))
    )


cli.add_command(hello)
