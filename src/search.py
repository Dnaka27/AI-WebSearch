"""Cliente Gemini com a ferramenta de Google Search (grounding)."""

from dataclasses import dataclass, field

from google import genai
from google.genai.types import GenerateContentConfig, GoogleSearch, Tool

DEFAULT_MODEL_ID = "gemini-3.8-flash"


@dataclass
class Source:
    title: str
    uri: str


@dataclass
class SearchResult:
    text: str
    sources: list[Source] = field(default_factory=list)


def get_client(api_key: str) -> genai.Client:
    return genai.Client(api_key=api_key)


def ask(client: genai.Client, query: str, model_id: str = DEFAULT_MODEL_ID) -> SearchResult:
    """Envia a pergunta ao Gemini com busca web ativada e retorna texto + fontes."""
    response = client.models.generate_content(
        model=model_id,
        contents=query,
        config=GenerateContentConfig(
            tools=[Tool(google_search=GoogleSearch())],
            response_modalities=["TEXT"],
        ),
    )

    candidate = response.candidates[0]
    text = "".join(part.text for part in candidate.content.parts if part.text)

    sources: list[Source] = []
    seen_uris: set[str] = set()
    grounding_metadata = getattr(candidate, "grounding_metadata", None)
    grounding_chunks = getattr(grounding_metadata, "grounding_chunks", None) or []
    for chunk in grounding_chunks:
        web = getattr(chunk, "web", None)
        uri = getattr(web, "uri", None)
        if web and uri and uri not in seen_uris:
            seen_uris.add(uri)
            title = getattr(web, "title", None) or uri
            sources.append(Source(title=title, uri=uri))

    return SearchResult(text=text, sources=sources)
