
import random

def coletar():
    return {
        "latencia_ms": random.randint(20, 350),
        "throughput_mbps": random.randint(100, 1200),
        "temperatura_transponder": random.randint(30, 95),
        "saude_antena": random.randint(40, 100),
        "beam_steering": random.choice(["OK", "DESALINHADO"])
    }
