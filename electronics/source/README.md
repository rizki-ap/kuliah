# Source of the Elektronika 1 slides (W1-W7)

- `w1`..`w7`: figure scripts (`*.py`) and deck builder (`build.js`, not in git: it contains answer keys)
- `ckt.py`, `common.py`, `lib.js`: shared helpers for W4-W7
- `sim/`: ngspice checks (`sp.py` needs `ngspice` on PATH). `t4.py`, `t5.py`, `n67.py`, `chk7.py`, `w7num.py` compute assignment/quiz answers and are not in git
- `images.zip`: all rendered figures. Unzip here to get `w1/img` ... `w7/img`

Figures (W4-W7): `pip install matplotlib numpy schemdraw`, create the `img` folder, then from inside `w4`..`w7` run `python circ.py` and `python figs.py`.

Decks: `build.js` needs Node with pptxgenjs, react-icons and sharp, plus the `apply_theme.js` / `validate.py` tools from Claude's pptx skill, which are not included. To change a slide, edit the `.pptx` in PowerPoint.
