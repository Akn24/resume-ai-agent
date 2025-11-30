"""
LangGraph agent for resume customization.

KEY CONCEPTS FOR FLUTTER/ANGULAR DEVELOPERS:

1. State Graph (like BLoC/Riverpod state machine):
   - Nodes: Functions that process state (like BLoC event handlers)
   - Edges: Valid transitions between nodes (like state transitions)
   - State: Shared data passed through the graph (like BLoC state)

2. Agent Flow:
   ANALYZE → GENERATE_QUESTIONS → WAIT (for user input) → CUSTOMIZE → COMPLETE

3. Comparison to Flutter:
   - StateGraph = State machine with explicit transitions
   - Nodes = Event handlers in BLoC
   - State = Your state class in BLoC/Riverpod
   - compile() = Building the state machine (like creating BLoC instance)
"""

from typing import TypedDict, Annotated, List
import operator
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
import os
import json

from app.models.schemas import AgentStep, ResumeGap, Question


class GraphState(TypedDict):
    """
    State for LangGraph (similar to BLoC State class).

    TypedDict provides type hints for the dictionary keys.
    Annotated with operator.add means the list will be appended to (not replaced).
    """
    session_id: str
    job_description: str
    resume_text: str

    # Analysis
    matched_skills: Annotated[List[str], operator.add]
    missing_skills: Annotated[List[str], operator.add]
    gaps: Annotated[List[dict], operator.add]
    match_score: float

    # Questions
    questions: Annotated[List[dict], operator.add]
    answers: dict

    # Output
    customized_resume: str
    changes_made: Annotated[List[str], operator.add]

    # Control
    current_step: str
    needs_more_questions: bool


def create_llm():
    """
    Create OpenAI LLM instance.

    For Angular/Flutter developers:
    - This is like creating a service instance (singleton pattern)
    - The API key is injected via environment variables (like Angular's environment.ts)
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in environment variables")

    return ChatOpenAI(
        model="gpt-4o",
        api_key=api_key,
        temperature=0.7,
    )


def analyze_resume(state: GraphState) -> GraphState:
    """
    Node 1: Analyze resume against job description.

    For Flutter/BLoC developers:
    - This is like an event handler in BLoC
    - Takes current state, processes it, returns new state
    - Similar to: on<AnalyzeResumeEvent>((event, emit) => { ... })
    """
    print(f"[AGENT] Analyzing resume for session: {state['session_id']}")

    llm = create_llm()

    # Create analysis prompt
    system_prompt = """You are an expert resume analyst and career coach.
Your task is to analyze a resume against a job description and provide detailed insights.

Return your analysis in the following JSON format:
{
    "matched_skills": ["skill1", "skill2"],
    "missing_skills": ["skill3", "skill4"],
    "gaps": [
        {
            "requirement": "The job requirement",
            "current_status": "What the resume shows",
            "suggestion": "How to address this",
            "priority": "high|medium|low"
        }
    ],
    "match_score": 75.5
}

Be thorough and specific. Focus on concrete skills, experiences, and qualifications."""

    user_prompt = f"""Job Description:
{state['job_description']}

Current Resume:
{state['resume_text']}

Analyze the resume against the job description and provide detailed insights."""

    # Call OpenAI API
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ]

    response = llm.invoke(messages)

    # Parse response
    try:
        # Extract JSON from response (LLM sometimes adds markdown formatting)
        content = response.content
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0]
        elif "```" in content:
            content = content.split("```")[1].split("```")[0]

        analysis = json.loads(content.strip())

        # Update state
        state["matched_skills"] = analysis.get("matched_skills", [])
        state["missing_skills"] = analysis.get("missing_skills", [])
        state["gaps"] = analysis.get("gaps", [])
        state["match_score"] = analysis.get("match_score", 0.0)
        state["current_step"] = AgentStep.QUESTIONING.value

        print(f"[AGENT] Analysis complete. Match score: {state['match_score']}%")

    except json.JSONDecodeError as e:
        print(f"[AGENT] Error parsing analysis: {e}")
        print(f"[AGENT] Response content: {response.content}")
        # Fallback
        state["matched_skills"] = []
        state["missing_skills"] = []
        state["gaps"] = []
        state["match_score"] = 0.0

    return state


def generate_questions(state: GraphState) -> GraphState:
    """
    Node 2: Generate clarifying questions based on analysis.

    For Flutter developers:
    - Another event handler in the state machine
    - Generates questions to fill gaps in the resume
    """
    print(f"[AGENT] Generating questions for session: {state['session_id']}")

    llm = create_llm()

    # Create questions prompt
    system_prompt = """You are a career coach helping customize a resume.
Based on the analysis, generate 3-5 clarifying questions to gather more information from the candidate.

Return your questions in JSON format:
{
    "questions": [
        {
            "id": "q1",
            "question": "The question text",
            "context": "Why you're asking this",
            "required": true
        }
    ]
}

Focus on:
1. Quantifying achievements
2. Uncovering relevant experience
3. Technical skills depth
4. Leadership and impact"""

    gaps_summary = "\n".join([
        f"- {gap['requirement']} (Priority: {gap['priority']})"
        for gap in state["gaps"][:5]  # Top 5 gaps
    ])

    user_prompt = f"""Resume Analysis Summary:
- Match Score: {state['match_score']}%
- Matched Skills: {', '.join(state['matched_skills'][:10])}
- Missing Skills: {', '.join(state['missing_skills'][:10])}

Top Gaps:
{gaps_summary}

Generate 3-5 strategic questions to help customize the resume."""

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ]

    response = llm.invoke(messages)

    try:
        content = response.content
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0]
        elif "```" in content:
            content = content.split("```")[1].split("```")[0]

        result = json.loads(content.strip())
        state["questions"] = result.get("questions", [])
        state["needs_more_questions"] = False

        print(f"[AGENT] Generated {len(state['questions'])} questions")

    except json.JSONDecodeError as e:
        print(f"[AGENT] Error parsing questions: {e}")
        state["questions"] = []

    return state


def customize_resume(state: GraphState) -> GraphState:
    """
    Node 3: Customize resume based on answers.

    For Flutter/BLoC developers:
    - Final transformation in the state machine
    - Takes all collected data and produces customized resume
    """
    print(f"[AGENT] Customizing resume for session: {state['session_id']}")

    llm = create_llm()

    # Format answers
    answers_text = "\n\n".join([
        f"Q: {q['question']}\nA: {state['answers'].get(q['id'], 'No answer provided')}"
        for q in state["questions"]
    ])

    system_prompt = """You are an expert resume writer.
Customize the resume to match the job description while maintaining authenticity.

Use the candidate's answers to enhance the resume with:
1. Quantified achievements
2. Relevant keywords from job description
3. Highlighted matching skills
4. Concrete examples and metrics

Return a JSON with:
{
    "customized_resume": "The full customized resume text",
    "changes_made": ["Summary of change 1", "Summary of change 2"]
}

Maintain the resume's original tone and structure. Only add information confirmed by the candidate."""

    user_prompt = f"""Job Description:
{state['job_description']}

Original Resume:
{state['resume_text']}

Analysis Gaps (Priority Items):
{json.dumps(state['gaps'][:5], indent=2)}

Candidate's Answers:
{answers_text}

Customize the resume based on this information."""

    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_prompt)
    ]

    response = llm.invoke(messages)

    try:
        content = response.content
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0]
        elif "```" in content:
            content = content.split("```")[1].split("```")[0]

        result = json.loads(content.strip())
        state["customized_resume"] = result.get("customized_resume", state["resume_text"])
        state["changes_made"] = result.get("changes_made", [])
        state["current_step"] = AgentStep.COMPLETED.value

        print(f"[AGENT] Resume customization complete. {len(state['changes_made'])} changes made")

    except json.JSONDecodeError as e:
        print(f"[AGENT] Error parsing customization: {e}")
        state["customized_resume"] = state["resume_text"]
        state["changes_made"] = []

    return state


def create_resume_agent():
    """
    Create the LangGraph agent.

    For Flutter/BLoC developers:
    - This is like building your state machine/BLoC
    - StateGraph = The state machine container
    - add_node = Register event handlers
    - add_edge = Define valid state transitions
    - compile = Build the executable graph
    """

    # Create state graph
    workflow = StateGraph(GraphState)

    # Add nodes (similar to registering event handlers in BLoC)
    workflow.add_node("analyze", analyze_resume)
    workflow.add_node("generate_questions", generate_questions)
    workflow.add_node("customize", customize_resume)

    # Define edges (state transitions)
    workflow.set_entry_point("analyze")  # Start here
    workflow.add_edge("analyze", "generate_questions")  # After analyze, generate questions
    workflow.add_edge("generate_questions", END)  # Pause for user input
    # Note: customize will be triggered separately when user provides answers
    workflow.add_edge("customize", END)  # End after customization

    # Compile the graph
    return workflow.compile()


async def run_agent(graph, initial_state: dict):
    """
    Execute the agent graph.

    For Flutter developers:
    - This is like calling bloc.add(event)
    - The graph processes through nodes automatically
    """
    result = await graph.ainvoke(initial_state)
    return result
