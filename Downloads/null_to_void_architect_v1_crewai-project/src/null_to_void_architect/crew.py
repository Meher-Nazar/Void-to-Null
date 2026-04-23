import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	FileReadTool,
	ScrapeWebsiteTool
)






@CrewBase
class NullToVoidArchitectCrew:
    """NullToVoidArchitect crew"""

    
    @agent
    def github_repository_code_auditor(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["github_repository_code_auditor"],
            
            
            tools=[				ScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            apps=[
                    "github/get_file",
                    ],
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def technical_documentation_writer(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["technical_documentation_writer"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    

    
    @task
    def audit_repository_structure(self) -> Task:
        return Task(
            config=self.tasks_config["audit_repository_structure"],
            markdown=False,
            
            
        )
    
    @task
    def generate_professional_readme(self) -> Task:
        return Task(
            config=self.tasks_config["generate_professional_readme"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the NullToVoidArchitect crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


