"""Pack the files we hand in. Regular Python is enough."""

from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Credit_Risk_Analysis_Submission.zip"

# An explicit list keeps rerun notebooks, internal reviews and local files out of the hand-in.
FILES = (
    "README.md",
    "06_Final_Project/Final_Report.pdf",
    "06_Final_Project/Final_Report.docx",
    "06_Final_Project/Final_Notebook.ipynb",
    "requirements.txt",
    "01_Dataset/credit_risk_dataset.csv",
    "01_Dataset/Dataset_Source.txt",
    "02_Abdelrahman/01_Descriptive_Statistics.ipynb",
    "02_Abdelrahman/02_Pearson_Correlation.ipynb",
    "02_Abdelrahman/03_Simple_Linear_Regression.ipynb",
    "02_Abdelrahman/04_Regression_Analysis.ipynb",
    "02_Abdelrahman/Research_Papers_7.docx",
    "03_Yousef/01_Data_Exploration.ipynb",
    "03_Yousef/02_Spearman_Correlation.ipynb",
    "03_Yousef/03_Simple_Regression.ipynb",
    "03_Yousef/Data_Dictionary.xlsx",
    "03_Yousef/Data_Quality_Report.docx",
    "03_Yousef/Research_Papers_7.docx",
    "04_Walaa/01_Data_Visualization.ipynb",
    "04_Walaa/02_Multiple_Linear_Regression.ipynb",
    "04_Walaa/03_Model_Evaluation.ipynb",
    "04_Walaa/Literature_Review.docx",
    "04_Walaa/References.docx",
    "04_Walaa/Research_Papers_7.docx",
)


def main():
    with TemporaryDirectory(dir=ROOT) as staging:
        candidate = Path(staging) / OUTPUT.name
        with ZipFile(candidate, "w") as archive:
            for name in FILES:
                # Use the hand-in date, not checkout timestamps, for a repeatable archive.
                entry = ZipInfo(f"Credit_Risk_Analysis/{name}", (2026, 12, 26, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, (ROOT / name).read_bytes(), compress_type=ZIP_DEFLATED)
        candidate.replace(OUTPUT)
    print(f"{OUTPUT.name}: {len(FILES)} files, {OUTPUT.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
