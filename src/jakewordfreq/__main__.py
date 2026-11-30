"""支持 ``python -m jakewordfreq`` 直接运行。"""

import sys

from jakewordfreq.cli import main

if __name__ == "__main__":
    sys.exit(main())
