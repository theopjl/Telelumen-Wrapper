import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from telelumen_wrapper import Telelumen

if __name__ == "__main__":
    
    filename = "../scripts/Xyblue.lss"

    channels = Telelumen.get_script_channels(filename)
    print(channels)