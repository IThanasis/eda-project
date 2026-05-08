# First EDA project

Exploratory Data Analysis playground: notebooks, a small dependency set, and room for datasets.

## Setup

1. Create a virtual environment (recommended):
  ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
  ```
2. Install dependencies:
  ```powershell
   pip install -r requirements.txt
  ```
3. Start Jupyter:
  ```powershell
   jupyter lab
  ```
   Open `notebooks/01_eda_template.ipynb` and replace the sample steps with your dataset.

## Layout

- `notebooks/` — analysis notebooks (number them so order stays clear).
- `data/` — put CSVs or other inputs here (avoid committing huge or sensitive files).

## Push to GitHub

Profile: [IThanasis](https://github.com/IThanasis). Create an empty repo named `first-eda-project` (no README on GitHub — this repo already has one), then:

```powershell
git remote add origin https://github.com/IThanasis/first-eda-project.git
git branch -M main
git push -u origin main
```

If `origin` already exists, use `git remote set-url origin https://github.com/IThanasis/first-eda-project.git` instead.