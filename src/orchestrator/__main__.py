
from orchestrator.tools.read_file import read_text

def main():
  readme_path = "README.md"
  readme_content = read_text(readme_path)
  print(readme_content)


# Start the program
if __name__ == "__main__":
  main()