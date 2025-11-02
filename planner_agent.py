from pydantic import BaseModel, Field
from agents import Agent

HOW_MANY_SEARCHES = 3

INSTRUCTIONS = f"You are a helpful research assistant. Given a query, come up with the set of searches \
to perform the best answer to the query. Output {HOW_MANY_SEARCHES} terms to query for."


class WebSearchItem(BaseModel):
    reason: str = Field(description="Your reasoning for why this search is importat to the query.")
    query: str = Field(description="The search term to use for web search.")


class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem] = Field(description="A list of Web searches to perform to best answer the query.")

planned_agent = Agent(
    name = "Planned Agent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type = WebSearchPlan
)