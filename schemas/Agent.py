from envyaml import EnvYAML
from typing import Any, List, Optional
from dotenv import load_dotenv
import inspect
import logging
from langchain_litellm import ChatLiteLLM
from langchain.agents import create_agent
from tools import tools


load_dotenv()

class Agent:


    def __init__(self, tools: Optional[List], agent, agent_model, name="DefaultAgent" ):
        self.agent = agent
        self.agent_model = agent_model
        self.name = name
        self.tools=tools


    @classmethod
    def config(
        cls,
        agent_model: ChatLiteLLM,
        agent_name: Optional[str] = None,
        agent_system_prompt: Optional[str] = None,
        agent_tools: Optional[List[Any]] = None,
    ) -> 'Agent':
        """
            Creates an Agent instance from given configurations
                Args:
                    path: Path to the YAML configuration file
                Returns:
                    An instance of the Agent class
        """
        try:
            name = agent_name if agent_name else "DefaultAgent"

            if agent_model is None:
                raise ValueError("agent_model is required")
            
            if agent_system_prompt is None:
                agent_system_prompt = "You are a helpful assistant."

            if agent_tools is None:
                agent_tools = []

            agent = create_agent(
                model=agent_model,
                system_prompt=agent_system_prompt,
                tools=agent_tools,
            )

            return cls(
                agent=agent,
                agent_model=agent_model,
                name=name,
                tools=agent_tools
            )
        except Exception as e:
            raise(f"Error initializing Agent: {e}")


    @classmethod
    def yaml_config(cls, path: str) -> 'Agent':
        """
            ## Creates an Agent instance from a YAML configuration file
                ### Args:
                    path: Path to the YAML configuration file
                ### Returns:
                    An instance of the Agent class
        """
        try:
                # Load YAML configuration
            agent_config = EnvYAML(str(path)).get('agent', {})

                # Create the model instance
            model_config = agent_config.get('model_config', {})
            agent_model = ChatLiteLLM(**model_config)

            templates = agent_config.get('templates', {})
            system_prompt = templates.get('system_prompt', "You are a helpful assistant.")
            tools_config = agent_config.get('tools', [])
            tool_instances = []
            
            if tools_config:
                for tool_item in tools_config:
                    tool_name = list(tool_item.keys())[0]
                    
                    # Validar si existe en helpers.tools
                    if not hasattr(tools, tool_name):
                        logging.error(
                            f"Tool '{tool_name}' not found in helpers.tools. "
                        )
                        continue  # Saltar esta tool y continuar con la siguiente
                    
                    # Obtener la tool del módulo
                    tool_function = getattr(tools, tool_name)
                    tool_instances.append(tool_function)
            agent_name = agent_config.get('name', "DefaultAgent")

                # Create the LangChain agent using langchain-liteLLM model
            langchain_agent = create_agent(
                model=agent_model,
                system_prompt=system_prompt,
                tools=tool_instances
            )

                # Returns a new Agent instance
            return cls(
                agent=langchain_agent,
                agent_model=agent_model.model,
                name=agent_name,
                tools=tool_instances
            )

        except Exception as e:
            raise ValueError(f"Error constructing Agent from YAML: {e}") from e


    def invoke(self, messages: list[dict]) -> dict:
        """
            Use invoke to interact with the agent
            Args:
                messages: List of message dicts to send to the agent
        """
        return self.agent.invoke(messages)


    def __repr__(self) -> str:
        """
            Just a way to show the agent info
        """
        return f"<Agent : name={self.name}, model={self.agent_model}, tools={self.tools}>"