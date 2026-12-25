"""Numerical identities for the unified DQG 1.3.1 variational source."""
from __future__ import annotations

import numpy as np


def _covariant_derivative_operator(metric: np.ndarray, hessian: np.ndarray) -> np.ndarray:
    """Return D_ab[Y] = g_ab Box(Y) - nabla_a nabla_b(Y)."""
    inverse = np.linalg.inv(metric)
    box_y = float(np.einsum("ab,ab->", inverse, hessian))
    return metric * box_y - hessian


def test_parent_field_equation_equals_action_derived_einstein_source() -> None:
    """The source-side GR form is algebraically identical to the parent variation."""
    metric = np.diag([-1.0, 1.0, 1.0, 1.0])
    rng = np.random.default_rng(1312026)

    ricci = rng.normal(size=(4, 4))
    ricci = 0.5 * (ricci + ricci.T)
    scalar_r = float(np.einsum("ab,ab->", np.linalg.inv(metric), ricci))

    hessian_r = rng.normal(size=(4, 4))
    hessian_r = 0.5 * (hessian_r + hessian_r.T)
    hessian_x = rng.normal(size=(4, 4))
    hessian_x = 0.5 * (hessian_x + hessian_x.T)
    d_r = _covariant_derivative_operator(metric, hessian_r)
    d_x = _covariant_derivative_operator(metric, hessian_x)

    mpl = 2.435
    mchi = 3.0
    zeta = -0.245330646335
    cosmological_constant = 0.11
    x_value = 0.13

    f_curvature = 1.0 + scalar_r / (3.0 * mchi**2)
    big_f = 0.5 * mpl**2 * f_curvature + zeta * x_value
    big_u = (
        0.5 * mpl**2
        * (scalar_r + scalar_r**2 / (6.0 * mchi**2) - 2.0 * cosmological_constant)
        + zeta * scalar_r * x_value
    )
    d_big_f = mpl**2 / (6.0 * mchi**2) * d_r + zeta * d_x

    # Twice the exact Jordan-frame metric-variation operator.
    parent_operator = (
        2.0 * big_f * ricci
        - big_u * metric
        + 2.0 * d_big_f
    )

    einstein_tensor = ricci - 0.5 * scalar_r * metric
    curvature_source = -mpl**2 / (3.0 * mchi**2) * (
        scalar_r * ricci
        - 0.25 * scalar_r**2 * metric
        + d_r
    )
    higgs_curvature_source = (
        -2.0 * zeta * x_value * ricci
        + zeta * scalar_r * x_value * metric
        - 2.0 * zeta * d_x
    )
    einstein_source_form = (
        mpl**2 * (einstein_tensor + cosmological_constant * metric)
        - curvature_source
        - higgs_curvature_source
    )

    np.testing.assert_allclose(
        parent_operator,
        einstein_source_form,
        rtol=2e-14,
        atol=2e-14,
    )


def test_trace_of_metric_variation_is_the_scalar_curvature_equation() -> None:
    """The trace contraction yields F R - 2 U + 3 Box(F)."""
    metric = np.diag([-1.0, 1.0, 1.0, 1.0])
    inverse = np.linalg.inv(metric)
    rng = np.random.default_rng(17012026)

    ricci = rng.normal(size=(4, 4))
    ricci = 0.5 * (ricci + ricci.T)
    scalar_r = float(np.einsum("ab,ab->", inverse, ricci))
    hessian_f = rng.normal(size=(4, 4))
    hessian_f = 0.5 * (hessian_f + hessian_f.T)

    f_value = 3.7
    u_value = -0.4
    d_f = _covariant_derivative_operator(metric, hessian_f)
    box_f = float(np.einsum("ab,ab->", inverse, hessian_f))

    tensor_trace = float(
        np.einsum(
            "ab,ab->",
            inverse,
            f_value * ricci - 0.5 * u_value * metric + d_f,
        )
    )
    scalar_trace = f_value * scalar_r - 2.0 * u_value + 3.0 * box_f
    assert np.isclose(tensor_trace, scalar_trace, rtol=2e-14, atol=2e-14)


def test_zero_higgs_curvature_coupling_retains_starobinsky_source() -> None:
    """The source rearrangement has the expected zeta -> 0 limit."""
    metric = np.diag([-1.0, 1.0, 1.0, 1.0])
    rng = np.random.default_rng(27122026)
    ricci = rng.normal(size=(4, 4))
    ricci = 0.5 * (ricci + ricci.T)
    scalar_r = float(np.einsum("ab,ab->", np.linalg.inv(metric), ricci))
    hessian_r = rng.normal(size=(4, 4))
    hessian_r = 0.5 * (hessian_r + hessian_r.T)
    d_r = _covariant_derivative_operator(metric, hessian_r)

    mpl, mchi = 2.435, 3.0
    bracket = scalar_r * ricci - 0.25 * scalar_r**2 * metric + d_r
    curvature_source = -mpl**2 / (3.0 * mchi**2) * bracket
    trace_bracket = float(np.einsum("ab,ab->", np.linalg.inv(metric), bracket))
    box_r = float(np.einsum("ab,ab->", np.linalg.inv(metric), hessian_r))

    # In four dimensions the trace of
    # R R_ab - (R^2/4)g_ab + D_ab[R] is exactly 3 Box(R).
    assert np.isclose(trace_bracket, 3.0 * box_r, rtol=2e-14, atol=2e-14)
    assert np.isfinite(curvature_source).all()
