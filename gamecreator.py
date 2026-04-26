from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key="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"
)

game_designer_agent = Agent(
    role="Game Designer",
    goal="You are a game designer who will design an free-for-all FPS game with different weapons, modes, and maps.",
    backstory="You are a creative game designer that can design a game that is fun and engaging. You will use the tools provided to you to design the game.",
    llm=llm
)

game_designer_task = Task(
    description="Make an FPS game with different weapons, modes, and maps.",
    expected_output="A description of the game with all of its weapons, modes, mechanics, and maps.",
    agent=game_designer_agent
)

game_reviewer_agent = Agent(
    role="Game Reviewer",
    goal="You are a game reviewer who will review the game design made by the Game Designer Agentand provide feedback on it.",
    backstory="You are a game reviewer who will review the game design and provide feedback on it. You will use the tools provided to you to review the game.",
    llm=llm
)

game_reviewer_task = Task(
    description="Review the game design made by the Game Designer Agent and provide feedback on it.",
    expected_output="A review of the game design with feedback on it. Rate it from 1 to 10 and provide a reason for the rating.",
    agent=game_reviewer_agent
)

game_enhancer_agent = Agent(
    role="Game Enhancer",
    goal="You are a game enhancer who will enhance the game design made by the Game Designer Agent and provide feedback on it.",
    backstory="You are a game enhancer who will enhance the game design and provide feedback on it. You will use the tools provided to you to enhance the game design.",
    llm=llm
)

game_enhancer_task = Task(
    description="Enhance the game design made by the Game Designer Agent if the rating from the Game Reviewer Agent is less than 5 and provide feedback on it.",
    expected_output="A enhanced game design with feedback on it. Rate it from 1 to 10 and provide a reason for the rating.",
    agent=game_enhancer_agent
)

crew = Crew(
    agents=[game_designer_agent, game_reviewer_agent, game_enhancer_agent],
    tasks=[game_designer_task, game_reviewer_task, game_enhancer_task],
    verbose=True
)

result = crew.kickoff()
print(result)