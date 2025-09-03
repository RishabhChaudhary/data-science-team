from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from .tools.custom_tool import CreateNotebookTool, RunNotebookTool

@CrewBase
class DataScienceTeam():
    """DataScienceTeam crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def data_science_manager(self) -> Agent:
        return Agent(
            config=self.agents_config['data_science_manager'],
            verbose=True
        )

    @agent
    def data_scientist(self) -> Agent:
        return Agent(
            config=self.agents_config['data_scientist'],
            verbose=True,
            tools=[CreateNotebookTool(), RunNotebookTool()],
            max_execution_time=500,
            max_retry_limit=3,
        )

    @task
    def plan_task(self) -> Task:
        return Task(
            config=self.tasks_config['plan_task'],
        )

    @task
    def data_scientist_task(self) -> Task:
        return Task(
            config=self.tasks_config['data_scientist_task'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the DataScienceTeam crew"""

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,

        )
