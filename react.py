from llama_index.core import Settings
from llama_index.core.agent.workflow import ReActAgent
from llama_index.core.tools import QueryEngineTool
from llama_index.core.workflow import Context

from index import index
from prompts import SYSTEM_PROMPT

query_engine = index.as_query_engine(similarity_top_k=4)

tool = QueryEngineTool.from_defaults(
    query_engine=query_engine,
    name="doc_search",
    description="Search the source document. Always use this before answering.",
)

agent = ReActAgent(
    tools=[tool],
    llm=Settings.llm,
    system_prompt=SYSTEM_PROMPT.strip(),
    verbose=True,
)


def create_context() -> Context:
    """Create a workflow context to preserve chat history across turns."""
    return Context(agent)


async def ask(question: str, ctx: Context | None = None) -> str:
    """Run the workflow-based ReAct agent against the indexed document."""
    response = await agent.run(user_msg=question, ctx=ctx)
    return str(response)
