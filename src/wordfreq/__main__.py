"""支持 ``python -m wordfreq`` 直接运行。"""

import sys

from wordfreq.cli import main

if __name__ == "__main__":
    sys.exit(main())
