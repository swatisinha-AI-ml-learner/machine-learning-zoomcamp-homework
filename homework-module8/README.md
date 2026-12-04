# Homework 8: Neural Networks (Curly vs Straight Hair)

A small PyTorch CNN that classifies curly and straight hair, trained with a
fixed seed on CPU, then trained further with data augmentation.

## Results

| Question | Answer |
|---|---|
| Q1 Loss | `nn.BCEWithLogitsLoss()` |
| Q2 Parameters | 20073473 |
| Q3 Median train accuracy (baseline) | 0.82 |
| Q4 Std of train loss (baseline) | 0.138 |
| Q5 Mean evaluation loss (augmented) | 1.079 |
| Q6 Mean of last 5 evaluation accuracies (augmented) | 0.72 |

Observation: train accuracy reached 1.00 while evaluation accuracy stayed
around 0.72, so the model still overfits. Mild augmentation helped
evaluation accuracy slightly, but evaluation loss got worse.

## Files

- `homework8.ipynb` - full notebook
- `history_baseline.json` - metrics for the first 10 epochs
- `history_augmented.json` - metrics for the 10 augmented epochs
- `requirements-cpu.txt` - pinned CPU dependencies

## How to reproduce (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-cpu.txt

Invoke-WebRequest -Uri "https://github.com/SVizor42/ML_Zoomcamp/releases/download/straight-curly-data/data.zip" -OutFile data.zip
Get-FileHash data.zip -Algorithm SHA256
Expand-Archive data.zip -DestinationPath .
```

The SHA256 must be
`9e53453e3017502f22860cb08558f0cdb343e102fb61feab75960616185e7d67`.

On Linux or Mac use `wget`, `sha256sum` and `unzip` instead.

Then open `homework8.ipynb`, select the `.venv` kernel and run all cells
from top to bottom. Do not run the model cell twice.

## Notes

- Seed 42, `num_workers=0`, CPU only, as the homework specifies.
- I used Python 3.13; the reference setup uses Python 3.11.
- `history_augmented.json` was rebuilt from the printed epoch values
  (rounded to 4 decimals) because the original loop only printed them.
- The dataset is not included in this repo (the zip is over 100 MB).