import sys
from streamlit.web import cli as stcli
from pathlib import Path

def main():
    script_path = Path(__file__).parent / "ui" / "index.py"
    
    sys.argv = ["streamlit", "run", str(script_path)]
    
    sys.exit(stcli.main())

if __name__ == "__main__":
    main()