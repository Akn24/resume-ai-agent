"""
LangGraph Agent module.

For Flutter/BLoC developers:
- LangGraph is a state machine framework (like state_machine package in Flutter)
- Think of it as a more sophisticated BLoC pattern with explicit state transitions
- Each node is like an event handler, edges define valid state transitions
"""

from app.agent.graph import create_resume_agent, run_agent

__all__ = ["create_resume_agent", "run_agent"]
