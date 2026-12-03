# Table of the pair matrix of the collisions between SR Euler fluids

Generator of `vlasov/ker/euler/gkyl_sr_fluid_coll_cross_tables.h` in gkeyll (read by
`gkyl_sr_fluid_coll_cross_priv.h`). Python with mpmath, numpy and scipy; not Maxima, because the
table needs about 10^4 quadratures of Bessel functions in extended precision.

    python gen_table.py                      # table.npy (about 10 minutes on 8 cores)
    python table_tools.py header <path>      # the C header
    python table_tools.py check 400          # interpolation error at random points
    python mc_check.py                       # the integrals against Monte Carlo sampling
    python ref_values.py                     # reference matrices of the unit test

- `bb_lmat.py`: the pair matrix of the Beliaev-Budker operator between two drifting
  Maxwell-Juttner distributions from single integrals over the collision rapidity (mpmath).
- `bb_eig.py`: its form in the frame that diagonalizes the block in the plane of the two
  four-velocities.
- `bb_fast.py`: the same integrals in double precision (used where they are well conditioned).
- `bb_norm.py`: the reference forms (exact for cold beams) that the table functions multiply.
