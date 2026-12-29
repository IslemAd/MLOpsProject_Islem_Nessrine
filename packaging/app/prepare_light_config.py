from pathlib import Path
import sys

path = Path(sys.argv[1])
s = path.read_text()
assert "import pandas as pd\nimport yaml" in s
s = s.replace("import pandas as pd\nimport yaml", "from typing import TYPE_CHECKING\nimport yaml\n\nif TYPE_CHECKING:\n    import pandas as pd")

for line in [
    "        values = df[self.column]",
    "        return pd.concat(",
    "        X, y = self.split_xy(pd.read_csv(path))",
]:
    assert line in s
    s = s.replace(line, "        import pandas as pd\n" + line, 1)

compile(s, str(path), "exec")
path.write_text(s)
