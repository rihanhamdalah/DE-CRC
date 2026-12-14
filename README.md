# Debounced-Episode Conformal Risk Control (DE-CRC)

Code for the paper *Debounced-Episode Conformal Risk Control: Distribution-free Guarantees on Missed and Late Fall Alerts in Multimodal IoT Monitoring* (submitted to *Internet of Things*, Elsevier).

DE-CRC is a calibration layer for any window-level fall detector. It treats a missed alert and a late alert after temporal debouncing as monotone episode losses and sets the firing threshold so that either rate stays below an operator-chosen level, with a finite-sample, distribution-free guarantee.

## Contents

| File | Purpose |
|---|---|
| `DE-CRC_notebook.ipynb` | The complete pipeline, with the outputs of the run reported in the paper |
| `export_highres_figures.py` | Optional cell: exports every figure as `Figure_N.pdf` and a 600 dpi `Figure_N.png` |
| `figures/` | The figures of the paper (vector PDF) |
| `requirements.txt` | Python packages used |

The first cell of the notebook maps every table and figure of the paper to the cell that produces it and to its output file.

## Data

All datasets are public and are not redistributed here.

* **UP-Fall Detection Dataset** (Martínez-Villaseñor et al., *Sensors* 19 (2019) 1988): download `CompleteDataSet.csv` from the dataset's website and place it at the path set in cell C04.
* **PAMAP2** (Reiss and Stricker, ISWC 2012) and **ExtraSensory** (Vaizman et al., *IEEE Pervasive Computing* 16 (2017)): downloaded automatically by cells C45 and C53.

## Running

The notebook was developed in Google Colab (Python 3, PyTorch, one GPU). It mounts Google Drive and stores all intermediate results in the folder set by `CKPT` in cell C02; change both paths to run elsewhere.

1. Runtime → Run all.
2. Cells C27, C66, C69, C70 and C71 train models under leave-one-subject-out cross-validation and take the longest. They are resumable: after an interruption, run all again and completed subjects are skipped.
3. All other results are computed from the saved out-of-sample predictions in a few minutes.

The global seed is 42. GPU training is not bit-for-bit deterministic, so retrained models can differ slightly in the third decimal; the calibration results reported in the paper are computed from the saved predictions.

Some comments and printed messages in the notebook are in Arabic; the code itself is language-independent.

## Naming

In the paper the front-end is called **Gated-TCN**; in the code it is the class `CRAFTNet`, and the storage folder is named `CRAFT`, an earlier working title.

## License

MIT (see `LICENSE`).
