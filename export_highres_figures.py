# ===== [C75] High-resolution figures for Elsevier (run once, before C33, C36, C68 and C72) =====
# Run order: C02 -> this cell -> C33 -> C36 -> C68 -> C72.
# Every figure these cells save is also written to {CKPT}/Figures_Elsevier as
# Figure_N.pdf (vector) and Figure_N.png (600 dpi). Nothing else in the cells changes.
import os, matplotlib.figure as _mf

FIG_DIR = f'{CKPT}/Figures_Elsevier'
os.makedirs(FIG_DIR, exist_ok=True)

FIG_MAP = {                      # notebook file name -> figure number in the paper
    'fig_mechanism':     'Figure_2',
    'fig_latency_floor': 'Figure_3',
    'fig_frontends':     'Figure_4',
    'fig_calsize':       'Figure_5',
    'fig_pertype':       'Figure_6',
    'fig_ltt':           'Figure_7',
    'fig_subject_shift': 'Figure_8',
    'fig_latency':       'Figure_9',
}

if not hasattr(_mf.Figure, '_orig_savefig'):
    _mf.Figure._orig_savefig = _mf.Figure.savefig

def _savefig_hr(self, fname, *args, **kwargs):
    out = _mf.Figure._orig_savefig(self, fname, *args, **kwargs)   # original file, unchanged
    stem, ext = os.path.splitext(os.path.basename(str(fname)))
    if stem in FIG_MAP:
        base = f'{FIG_DIR}/{FIG_MAP[stem]}'
        if ext == '.pdf':
            _mf.Figure._orig_savefig(self, base + '.pdf', bbox_inches='tight')
        elif ext == '.png':
            _mf.Figure._orig_savefig(self, base + '.png', dpi=600, bbox_inches='tight')
            print(f'  saved {FIG_MAP[stem]}.pdf / .png (600 dpi)')
    return out

_mf.Figure.savefig = _savefig_hr
print('High-resolution export active ->', FIG_DIR)
