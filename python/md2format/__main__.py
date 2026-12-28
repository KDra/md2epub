import subprocess
import sys

from . import find_bin

sys.exit(subprocess.call([find_bin(), *sys.argv[1:]]))
