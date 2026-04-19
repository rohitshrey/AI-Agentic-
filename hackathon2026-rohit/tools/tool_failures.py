# starter file
import random

def simulate_failure():
    if random.random() < 0.2:
        raise Exception("Simulated failure")