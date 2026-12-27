
from dotenv import load_dotenv
from orchestrator.lmm.agent import Agent
from orchestrator.tools import FUNCTIONS, TOOLS

def main():
  load_dotenv()  # loads GEMINI_API_KEY, so call it first
  agent = Agent(TOOLS, FUNCTIONS)
  print(agent.ask("Read notes.txt and summarise it."))


# Start the program
if __name__ == "__main__":
  main()