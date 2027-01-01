# Mathematical audit notes

For the hard-truncated NFW model, let `c_t = r_t/r_s`:

`M(<r_t) = 4 pi rho_s r_s^3 [ln(1+c_t) - c_t/(1+c_t)]`

Therefore:

`rho_s = M_target / {4 pi r_s^3 [ln(1+c_t) - c_t/(1+c_t)]}`

For the cored isothermal model, let `x_t = r_t/r_c`:

`M(<r_t) = 4 pi rho_0 r_c^3 [x_t - arctan(x_t)]`

Therefore:

`rho_0 = M_target / {4 pi r_c^3 [x_t - arctan(x_t)]}`

Projection:

`Sigma(R) = 2 integral_0^sqrt(r_t^2-R^2) rho(sqrt(R^2+z^2)) dz`

and:

`kappa(R) = Sigma(R)/Sigma_crit`.

The two projection implementations in `audit_profiles.py` are evaluated through
different integration variables. Their agreement is a numerical consistency
check, not a proof that the physical model is realistic.
