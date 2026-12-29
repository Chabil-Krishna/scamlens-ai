from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)

url = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"

zip_path = DATA_DIR / "sms_spam.zip"
dataset_path = DATA_DIR / "SMSSpamCollection"

if not dataset_path.exists():
    print("Downloading dataset...")
    urlretrieve(url, zip_path)

    with ZipFile(zip_path, "r") as file:
        dataset_path.write_bytes(file.read("SMSSpamCollection"))

    zip_path.unlink()
    print("Dataset downloaded successfully!")
else:
    print("Dataset already exists.")

print(f"Dataset location: {dataset_path}")