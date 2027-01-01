# sim/

Independent oracles (`julia/`, `matlab/`) and committed golden vectors (`golden/`). Written from the equations, never from the C++ sources.

`evidence/` holds the scripts that reproduce numbers quoted in the design documents (Python with NumPy):

```bash
python3 sim/evidence/minphase_winding.py   # self-test of the minimum-phase check
python3 sim/evidence/delay_basin.py        # basin widths of ADR-0011
```
