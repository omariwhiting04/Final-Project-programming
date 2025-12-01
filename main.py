from tokenizer import tokenize
from parser import Parser
from generator import generate_json, generate_yaml

def run():
    cmd = input("Enter InfraLang command: ")

    tokens = tokenize(cmd)
    parser = Parser(tokens)
    ast = parser.parse()

    print("\n=== JSON Output ===")
    print(generate_json(ast))

    print("\n=== YAML Output ===")
    print(generate_yaml(ast))

if __name__ == "__main__":
    run()
