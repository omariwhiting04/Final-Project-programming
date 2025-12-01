class VMNode:
    def __init__(self, name, cpu, ram, os, region):
        self.type = "vm"
        self.name = name
        self.cpu = cpu
        self.ram = ram
        self.os = os
        self.region = region

class BucketNode:
    def __init__(self, name, retention, region):
        self.type = "bucket"
        self.name = name
        self.retention = retention
        self.region = region

class NetworkNode:
    def __init__(self, name, cidr):
        self.type = "network"
        self.name = name
        self.cidr = cidr

class DBNode:
    def __init__(self, name, engine, size, region):
        self.type = "database"
        self.name = name
        self.engine = engine
        self.size = size
        self.region = region
