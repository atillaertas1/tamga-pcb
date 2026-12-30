"""IPC-2141 mikroşerit hesabı (KiCad gerekmez)."""
import pytest

from tamga_pcb import impedance


def test_four_layer_50_ohm_is_a_normal_track():
    r = impedance.track_for(50, 4)
    assert 0.30 <= r["track_mm"] <= 0.40 and abs(r["impedance_ohm"] - 50) < 0.5 and "warning" not in r


def test_usb_pair_on_four_layers():
    r = impedance.track_for(90, 4, diff_gap_mm=0.15)
    assert 0.2 <= r["track_mm"] <= 0.3 and r["gap_mm"] == 0.15


def test_two_layers_warn_that_controlled_impedance_is_impractical():
    r = impedance.track_for(90, 2, diff_gap_mm=0.15)
    assert r["track_mm"] > 1.0 and "4 layers" in r["warning"]


def test_six_layer_50_ohm_uses_the_outer_3313_prepreg():
    r = impedance.track_for(50, 6)
    assert "JLC06161H-3313" in r["model"]
    assert r["track_mm"] == 0.149 and "warning" not in r
    assert impedance.microstrip_z0(r["track_mm"], 0.0994, 4.1) == pytest.approx(50, abs=0.5)


def test_usb_pair_on_six_layers():
    r = impedance.track_for(90, 6, diff_gap_mm=0.15)
    assert r["track_mm"] == 0.145 and r["gap_mm"] == 0.15
    assert impedance.diff_z(r["track_mm"], r["gap_mm"], 0.0994, 4.1) == pytest.approx(90, abs=0.5)


def test_custom_stackup_overrides_six_layer_default():
    custom = impedance.track_for(50, 6, h_mm=0.18, er=3.9)
    assert custom == impedance.track_for(50, 8, h_mm=0.18, er=3.9)


def test_eight_layers_need_a_stackup():
    with pytest.raises(ValueError, match="stackup"):
        impedance.track_for(50, 8)
