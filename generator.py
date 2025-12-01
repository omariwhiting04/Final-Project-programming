import json

def generate_json(node):
    return json.dumps(node.__dict__, indent=4)

def generate_yaml(node):
    lines = []
    for k, v in node.__dict__.items():
        lines.append(f"{k}: {v}")
    return "\n".join(lines)
