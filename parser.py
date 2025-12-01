from ast_nodes import *
from tokenizer import tokenize

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def match(self, expected):
        if self.pos < len(self.tokens) and self.tokens[self.pos].value == expected:
            self.pos += 1
        else:
            raise Exception(f"Expected '{expected}', got '{self.tokens[self.pos].value}'")

    def consume(self, type):
        tok = self.tokens[self.pos]
        if tok.type != type:
            raise Exception(f"Expected token {type}, got {tok.type}")
        self.pos += 1
        return tok.value

    def parse(self):
        cmd = self.tokens[self.pos].value

        if cmd == "deploy":
            return self.parse_deploy()
        elif cmd == "create":
            return self.parse_create()
        else:
            raise Exception(f"Unknown command: {cmd}")

    def parse_deploy(self):
        self.match("deploy")
        resource = self.consume("IDENT")

        if resource == "vm":
            return self.parse_vm()
        elif resource == "database":
            return self.parse_db()
        else:
            raise Exception(f"Unknown deploy resource: {resource}")

    def parse_create(self):
        self.match("create")
        resource = self.consume("IDENT")

        if resource == "bucket":
            return self.parse_bucket()
        elif resource == "network":
            return self.parse_network()
        else:
            raise Exception(f"Unknown create resource: {resource}")

    def parse_vm(self):
        name = self.parse_param("name")
        cpu = self.parse_param("cpu")
        ram = self.parse_param("ram")
        os = self.parse_param("os")
        region = self.parse_param("region")
        return VMNode(name, cpu, ram, os, region)

    def parse_bucket(self):
        name = self.parse_param("name")
        retention = self.parse_param("retention")
        region = self.parse_param("region")
        return BucketNode(name, retention, region)

    def parse_network(self):
        name = self.parse_param("name")
        cidr = self.parse_param("cidr")
        return NetworkNode(name, cidr)

    def parse_db(self):
        name = self.parse_param("name")
        engine = self.parse_param("engine")
        size = self.parse_param("size")
        region = self.parse_param("region")
        return DBNode(name, engine, size, region)

    def parse_param(self, key):
        self.match(key)
        self.match("=")

        tok = self.tokens[self.pos]

        if tok.type in ["IDENT", "NUMBER", "SIZE", "DURATION", "CIDR"]:
            self.pos += 1
            return tok.value

        raise Exception(
            f"Expected IDENT, NUMBER, SIZE, DURATION, or CIDR for '{key}', got {tok.type}"
    )

