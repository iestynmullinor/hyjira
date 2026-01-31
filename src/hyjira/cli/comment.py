import typer

app = typer.Typer()


@app.command()
def comment() -> None:
    print("not implemented yet...")
