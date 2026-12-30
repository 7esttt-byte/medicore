"""Tests for Models"""

from medicore.models import Patient


def test_patient_model():
    patient = Patient()
    assert patient is not None
