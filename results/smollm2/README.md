# Notes on the committed outputs

These files are the printed output of the runs. Where a script has changed since its run, the output is kept as run (a rerun needs the model) and the note below says how to read it.

- `freesigns.txt`: lines 10 and 11 flip the same 16,598 signs. The run's "smallest" ranking flipped every favored sign tied at its threshold, and thousands of them share one value, so the nominal counts 8,000 and 16,000 both flipped the same 16,598 signs. Line 16's "smallest, 8000" and line 17's second pass give nominal counts. `smol_freesigns.py` flips exactly the nominal count and prints the count flipped beside it.
- `diag_bin.txt` and `diag_fp.txt`: line 2's 100% is the 99.9% threshold, printed at zero decimals.
- `c85b.txt`: line 11's "softmax-aware" is the earlier name of the uniform-centered gain fit, the name `smol_c84.py` and `smol_c85b.py` print for the same formula. Line 1's "signs changed 29.3%" was counted with the sign function, which counts every exact zero of the teacher's embedding as a changed sign; `smol_c85b.py` counts zeros as positive. No committed output records how many embedding values are exactly zero, so under the script's count the figure is at most 29.3%, lower by the share of zero entries whose fitted value is not negative.
