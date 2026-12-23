import os

# Assets and saves use paths relative to this folder, so always run from here
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from src.core.engine import Engine

if __name__ == "__main__":
    engine = Engine()
    engine.run()
