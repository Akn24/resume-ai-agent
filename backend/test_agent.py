"""
Test script to demonstrate the LangGraph agent.

For Flutter developers:
- This is like writing widget tests or integration tests
- Demonstrates how to use the agent programmatically
"""

import asyncio
from app.agent.graph import create_resume_agent
from app.models.schemas import AgentStep
import json


async def test_resume_agent():
    """Test the complete agent workflow"""

    print("=" * 70)
    print("🤖 Resume AI Agent - Test Demo")
    print("=" * 70)
    print()

    # Sample data
    job_description = """
Senior Flutter Developer

We are seeking an experienced Flutter developer to join our team.

Requirements:
- 3+ years of Flutter development experience
- Strong knowledge of Dart and Flutter ecosystem
- Experience with state management (BLoC, Riverpod, or Provider)
- Clean Architecture and MVVM patterns
- Experience with REST APIs and async programming
- Git and CI/CD knowledge
- AWS or cloud platform experience is a plus
- React or web development experience is a bonus

Responsibilities:
- Lead mobile app development projects
- Mentor junior developers
- Write clean, maintainable code
- Implement new features and improvements
"""

    resume_text = """
ANKIT KUMAR
Flutter Developer

EXPERIENCE
3+ years of professional Flutter development experience

SKILLS
- Flutter & Dart
- MVVM Architecture
- Clean Architecture
- Riverpod, BLoC state management
- Angular framework
- AWS (EC2, Lambda, S3)
- Git, CI/CD

ACHIEVEMENTS
- Built multiple production Flutter apps
- Implemented clean architecture in mobile projects
- Experience with frontend development
"""

    print("📋 Job Description:")
    print("-" * 70)
    print(job_description[:200] + "...")
    print()

    print("📄 Resume:")
    print("-" * 70)
    print(resume_text[:200] + "...")
    print()
    print("=" * 70)
    print()

    # Create agent
    print("🔧 Creating LangGraph agent...")
    agent = create_resume_agent()
    print("✅ Agent created successfully!")
    print()

    # Initial state
    initial_state = {
        "session_id": "test-session-123",
        "job_description": job_description,
        "resume_text": resume_text,
        "matched_skills": [],
        "missing_skills": [],
        "gaps": [],
        "match_score": 0.0,
        "questions": [],
        "answers": {},
        "customized_resume": "",
        "changes_made": [],
        "current_step": AgentStep.ANALYZING.value,
        "needs_more_questions": False,
    }

    print("🔍 Step 1: Analyzing resume against job description...")
    print("-" * 70)

    try:
        # Run analysis and question generation
        result = await agent.ainvoke(initial_state)

        print(f"✅ Analysis complete!")
        print()
        print(f"📊 Match Score: {result['match_score']}%")
        print()
        print(f"✨ Matched Skills ({len(result['matched_skills'])}):")
        for skill in result['matched_skills'][:5]:
            print(f"   ✓ {skill}")
        if len(result['matched_skills']) > 5:
            print(f"   ... and {len(result['matched_skills']) - 5} more")
        print()

        print(f"❌ Missing Skills ({len(result['missing_skills'])}):")
        for skill in result['missing_skills'][:5]:
            print(f"   ✗ {skill}")
        if len(result['missing_skills']) > 5:
            print(f"   ... and {len(result['missing_skills']) - 5} more")
        print()

        print(f"🎯 Key Gaps ({len(result['gaps'])}):")
        for i, gap in enumerate(result['gaps'][:3], 1):
            print(f"   {i}. [{gap['priority'].upper()}] {gap['requirement']}")
            print(f"      Current: {gap['current_status']}")
            print(f"      Suggestion: {gap['suggestion']}")
            print()

        print("=" * 70)
        print()

        print("❓ Step 2: Generated Clarifying Questions")
        print("-" * 70)

        questions = result['questions']
        print(f"Generated {len(questions)} questions:")
        print()

        for i, q in enumerate(questions, 1):
            print(f"{i}. {q['question']}")
            print(f"   Context: {q['context']}")
            print(f"   Required: {q['required']}")
            print()

        print("=" * 70)
        print()

        # Simulate user answers
        print("💬 Step 3: Simulating User Answers...")
        print("-" * 70)

        # Mock answers
        mock_answers = {}
        for q in questions[:3]:  # Answer first 3 questions
            mock_answers[q['id']] = "Yes, I have 3 years of experience with this. I led multiple projects implementing this feature with measurable success."

        result['answers'] = mock_answers

        print(f"Provided {len(mock_answers)} answers")
        print()

        # Run customization
        from app.agent.graph import customize_resume

        print("🎨 Step 4: Customizing Resume...")
        print("-" * 70)

        final_result = customize_resume(result)

        print("✅ Resume customization complete!")
        print()
        print(f"📝 Changes Made ({len(final_result['changes_made'])}):")
        for i, change in enumerate(final_result['changes_made'], 1):
            print(f"   {i}. {change}")
        print()

        print("📄 Customized Resume (preview):")
        print("-" * 70)
        customized = final_result['customized_resume']
        print(customized[:500] + "..." if len(customized) > 500 else customized)
        print()

        print("=" * 70)
        print("✨ Test completed successfully!")
        print("=" * 70)

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    print()
    print("Starting agent test...")
    print()

    # Check for API key
    import os
    from dotenv import load_dotenv

    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  WARNING: OPENAI_API_KEY not found in environment!")
        print("Please set your API key in the .env file")
        print()
        exit(1)

    asyncio.run(test_resume_agent())
