import sys
import os

print("\n--- Python Environment Audit ---")
print(f"Python Version: {sys.version}")
print(f"Executable Path: {sys.executable}")
print(f"Is Virtual Env: {sys.prefix != sys.base_prefix}")
print("--------------------------------\n")
