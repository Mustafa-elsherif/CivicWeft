"""Local MCP endpoint. Only typed queries over the public release data."""
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from civic import COUNTRIES, INDICATORS
from civic.agent import ask
from civic.compare import comparison
from civic.series import trend

app=FastMCP('CivicWeft')
READ=ToolAnnotations(readOnlyHint=True,destructiveHint=False,idempotentHint=True,openWorldHint=False)


@app.tool(annotations=READ)
def catalog() -> dict[str,object]:
    """List supported ISO3 codes and population shares for 2010 to 2024."""
    return dict(countries=COUNTRIES,indicators=INDICATORS)


@app.tool(annotations=READ)
def ask_indicator(question: str) -> dict[str,object]:
    """Resolve a short Arabic or English question into dated evidence or abstain."""
    return ask(question)


@app.tool(annotations=READ)
def compare(countries: list[str], metric: str, years: list[int]) -> dict[str,object]:
    """Compare two places or two years with second minus first in percentage points."""
    return comparison(countries,metric,years)


@app.tool(annotations=READ)
def series(country: str,metric: str,start: int=2010,end: int=2024) -> dict[str,object]:
    """Review a national series with missing years and adjacent changes."""
    return trend(country,metric,start,end)


if __name__=='__main__':
    app.run(transport='stdio')
