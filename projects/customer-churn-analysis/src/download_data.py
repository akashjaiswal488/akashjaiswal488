"""Download and verify the public IBM Telco Customer Churn sample."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

URL = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
EXPECTED_SHA256 = "16320c9c1ec72448db59aa0a26a0b95401046bef5d02fd3aeb906448e3055e91"
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "raw" / "Telco-Customer-Churn.csv"

def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading dataset from: {URL}")
    with urlopen(URL, timeout=60) as response:
        content = response.read()
    actual = sha256(content).hexdigest()
    if actual != EXPECTED_SHA256:
        raise SystemExit(
            "Dataset checksum mismatch. The upstream file may have changed. "
            f"Expected {EXPECTED_SHA256}, received {actual}. Review the source before continuing."
        )
    OUTPUT.write_bytes(content)
    print(f"Verified {len(content):,} bytes; saved to {OUTPUT}")

if __name__ == "__main__":
    main()
