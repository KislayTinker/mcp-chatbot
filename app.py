import asyncio

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from mcp_use import MCPAgent, MCPClient
import os

async def run_memory_chat():
    """Run a chat using MCPAgent's built-in conversation memory."""
    load_dotenv()
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    # Configure file path 
    config_path = "browser_mcp.json"

    print("Initializing Chat...")

    # Create MCP client and AGent with memory enabled
    client = MCPClient.from_config_file(config_path)
    llm = ChatGroq(model="openai/gpt-oss-20b")

    # Create Agent with memory enabled
    agent = MCPAgent(
        llm = llm,
        client = client,
        max_steps = 15,
        memory_enabled = True,
    )

    print("\n==== Interactive MCP Chat ====")
    print("Type 'exit' or 'quit' to end the chat.")
    print("Type 'clear' to clear the memory.")
    print("====================================")

    try:
        # main chat loop
        while True:
            # get user input
            user_input = input("\nYou: ")

            # check for exit commands
            if user_input.lower() in ['exit', 'quit']:
                print("Exiting...")
                break

            # check for clear commands
            if user_input.lower() == 'clear':
                agent.clear_conversation_history()
                print("Clearing memory...")
                continue

            # generate response
            print("\nAssistant: ", end="", flush=True)

            try:
                response = await agent.run(user_input)
                print(response)
            except Exception as e:
                print(f"\nError: {e}")

    except KeyboardInterrupt:
        print("\nInterrupted by user. Exiting...")

    finally:
        if client and client.sessions:
            await client.close_all_sessions()


if __name__ == "__main__":
    asyncio.run(run_memory_chat())