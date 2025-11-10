import os
import re
from schemas.Agent import Agent
from dotenv import load_dotenv



load_dotenv()


# Ejemplos de uso del agente definido en YAML
if __name__ == "__main__":
    agent = Agent.yaml_config("agents/defatult_agent.yaml")
    print(agent)

    #     # Ejemplo 1: Pregunta simple
    # print("=" * 60)
    # print("EJEMPLO 1: Pregunta simple")
    # print("=" * 60)
    
    # user_message = "¿Qué es langchain y cómo funciona?"
    
    # result = agent.invoke({
    #     "messages": [
    #         {"role": "user", "content": user_message}
    #     ]
    # })
    
    # print(f"\nPregunta: {user_message}")
    # print(f"\nKeyWords:\n{result['messages'][2]}")
    # print(f"\nRespuesta del agente:\n{result['messages'][-1].content}")
    
    #     # Ejemplo 2: Pregunta técnica compleja
    # print("\n" + "=" * 60)
    # print("EJEMPLO 2: Pregunta técnica")
    # print("=" * 60)
    
    # user_message_2 = "Dame información sobre la arquitectura de microservicios y sus ventajas en sistemas distribuidos"
    
    # result_2 = agent.invoke({
    #     "messages": [
    #         {"role": "user", "content": user_message_2}
    #     ]
    # })
    
    # print(f"\nPregunta: {user_message_2}")
    # print(f"\nKeyWords:\n{result_2['messages'][2]}")
    # print(f"\nRespuesta del agente:\n{result_2['messages'][-1].content}")
    
    #     # Ejemplo 3: Búsqueda con palabras clave específicas
    # print("\n" + "=" * 60)
    # print("EJEMPLO 3: Búsqueda específica")
    # print("=" * 60)
    
    # user_message_3 = "Que es LangChain y como se integra con modelos de lenguaje grandes?"
    
    # result_3 = agent.invoke({
    #     "messages": [
    #         {"role": "user", "content": user_message_3}
    #     ]
    # })
    
    # print(f"\nPregunta: {user_message_3}")
    # print(f"\nKeyWords:\n{result_3['messages'][2]}")
    # print(f"\nRespuesta del agente:\n{result_3['messages'][-1].content}")