# University Research Agent Workflow
# -> User inputs a university-related topic
# -> Generate academic search queries about universities
# -> Search the web for university data (rankings, programs, faculty)
# -> Summarize results into structured academic insights
# -> Generate a university research report
import json
import logging

from app.utils.openai import oa_client
from app.utils.tavily import tavily_client

from .prompt import REPORT_SYSTEM_PROMPT
from .schema import QueriesSchema

logger = logging.getLogger(__name__)

def generate_queries(topic: str)->QueriesSchema:

    response = oa_client.chat.completions.parse(
        model="arcee-ai/trinity-large-preview:free",
        messages= [{
            "role": "system",
            "content": "Generate 5 search queries to research universities related to the topic. Focus on university rankings, academic programs, research labs, notable faculty, and research impact."
        }, {
            "role": "user",
            "content": f"Generate a list of search queries to find universities related to: {topic}"
        }],
        response_format=QueriesSchema
    )


    if not response:
        raise ValueError("No Response from the API")

    parsed_data = response.choices[0].message.parsed.model_dump() #type: ignore
    logger.info(f"Generated Queries: {parsed_data}")


    return QueriesSchema(**parsed_data) 

def search_web(query: str)->str:
    result = tavily_client.search(query=query, search_depth="advanced", include_raw_content="markdown")
    print(f"Search Result: {result}")

    response = oa_client.chat.completions.create(
        model="nvidia/nemotron-3-nano-30b-a3b:free",
        messages= [{
            "role": "system",
            "content": "Summarize these search results into structured academic insights about universities. Extract: university names, key research areas, notable programs, major achievements, relevant statistics (rankings, enrollment, acceptance rates), and source URLs."
        }, {
            "role": "user",
            "content": f"Search Results: {json.dumps(result)}"
        }],
        extra_body={"reasoning": {"enabled": True}}
    )

    return response.choices[0].message.content #type: ignore

def generate_report(topic: str, research_context: str)->str:
    response = oa_client.chat.completions.create(
        model="nvidia/nemotron-3-nano-30b-a3b:free",
        messages= [{
            "role": "system",
            "content": REPORT_SYSTEM_PROMPT.format(
                research_context=research_context
            ),
        }, {
            "role": "user",
            "content": f"Topic: {topic}"
        }],
        extra_body={"reasoning": {"enabled": True}}
    )

    return response.choices[0].message.content #type: ignore