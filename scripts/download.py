import hashlib
import shutil
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REVISION = "c1f9ee939b7d05667af864ee1cb066393154bf85"
SOURCE = (
    "https://huggingface.co/datasets/Yelp/yelp_review_full/resolve/"
    f"{REVISION}/yelp_review_full/train-00000-of-00001.parquet"
)
SHA256 = "da3ca3dcc52b1e2e44195b53668610d645a59010a985dd45aa12e1109cd44601"
PARQUET = DATA / "train.parquet"


def has_expected_hash(path):
    if not path.is_file():
        return False
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == SHA256


def main():
    DATA.mkdir(exist_ok=True)
    if has_expected_hash(PARQUET):
        print("Parquet local verificado con SHA-256.")
        return

    partial = PARQUET.with_suffix(".part")
    try:
        for attempt in range(3):
            try:
                with urllib.request.urlopen(SOURCE, timeout=60) as response:
                    with partial.open("wb") as target:
                        shutil.copyfileobj(response, target)
                if not has_expected_hash(partial):
                    raise OSError("El SHA-256 del Parquet no coincide.")
                partial.replace(PARQUET)
                print("Parquet descargado y verificado con SHA-256.")
                return
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(2**attempt)
    finally:
        partial.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
