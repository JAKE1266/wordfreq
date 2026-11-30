"""jakewordfreq —— 零依赖的中英混排词频统计命令行工具。

::

    from jakewordfreq import frequencies, tokenize

    tokenize("我爱 Python")
"""

from jakewordfreq.core.counts import frequencies, load_stopwords, tokenize
from jakewordfreq.core.render import render_table

__version__ = "1.0.1"

__all__ = ["frequencies", "load_stopwords", "render_table", "tokenize", "__version__"]
