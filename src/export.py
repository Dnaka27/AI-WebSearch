"""Exportação do resultado da pesquisa para Markdown e PDF."""

import io

from markdown import markdown
from xhtml2pdf import pisa

from .search import SearchResult


def to_markdown(query: str, result: SearchResult) -> str:
    lines = [f"# Pesquisa: {query}", "", result.text]

    if result.sources:
        lines += ["", "## Fontes", ""]
        lines += [f"{i}. [{source.title}]({source.uri})" for i, source in enumerate(result.sources, start=1)]

    return "\n".join(lines)


def to_pdf(query: str, result: SearchResult) -> bytes:
    html = markdown(to_markdown(query, result))
    buffer = io.BytesIO()
    pisa.CreatePDF(io.StringIO(html), dest=buffer)
    return buffer.getvalue()
