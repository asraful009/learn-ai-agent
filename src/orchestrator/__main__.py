
from dotenv import load_dotenv
from orchestrator.lmm.agent import Agent



def main():
  load_dotenv()  # loads GEMINI_API_KEY, so call it first
  agent = Agent("You are a helpful teacher.")
  answer = agent.ask("What is the capital of France?")
  print(f"Answer: {answer}")


# Start the program
if __name__ == "__main__":
  main()