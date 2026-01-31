import typer
from hyjira.cli.comment import app as comment
from hyjira.cli.list import app as list
from hyjira.cli.interact import app as interact
from hyjira.cli.describe import app as describe


app = typer.Typer()
app.add_typer(comment)
app.add_typer(list)
app.add_typer(interact)
app.add_typer(describe)
