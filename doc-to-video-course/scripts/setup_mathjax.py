"""Download and cache MathJax v3 (tex-svg.js) locally for offline 1080p SVG math rendering."""
import argparse
import os
import urllib.request
from typing import Optional

MATHJAX_VERSION = "3.2.2"
MATHJAX_URL = f"https://cdn.jsdelivr.net/npm/mathjax@{MATHJAX_VERSION}/es5/tex-svg.js"
DEFAULT_CACHE = os.path.expanduser("~/.cache/doc-to-video-course")


def ensure_mathjax(mathjax_dir: Optional[str] = None) -> str:
    """Return a local directory containing MathJax tex-svg.js, downloading it once if absent."""
    target = mathjax_dir or os.path.join(
        os.environ.get("D2V_CACHE_DIR", DEFAULT_CACHE), "mathjax"
    )
    js_path = os.path.join(target, "tex-svg.js")
    if os.path.isfile(js_path) and os.path.getsize(js_path) > 100_000:
        return target

    os.makedirs(target, exist_ok=True)
    tmp_path = js_path + ".tmp"
    urllib.request.urlretrieve(MATHJAX_URL, tmp_path)
    os.replace(tmp_path, js_path)
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", default=None, help="Target MathJax cache directory")
    args = parser.parse_args()
    out = ensure_mathjax(args.dir)
    print(f"MathJax SVG ready at: {out}")
