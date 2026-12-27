from . import read_file

TOOLS = [read_file.SCHEMA]
FUNCTIONS = {"read_text": read_file.read_text}
