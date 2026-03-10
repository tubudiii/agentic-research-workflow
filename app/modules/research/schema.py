from pydantic import BaseModel, Field

class QueriesSchema(BaseModel):
    queries: list[str] = Field(description="List of search queries to research universities related to the topic")

class ResearchInput(BaseModel):
    topic: str = Field(description="University-related research topic, e.g. 'Top universities for AI research'")