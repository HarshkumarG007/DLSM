import os
import subprocess
import sys
from pathlib import Path
import pandas as pd
import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SRC_DIR = REPO_ROOT / "src"

def _run_cli(args):
    cmd = [sys.executable, "-m", "dlsm.cli"] + args
    env = dict(os.environ, PYTHONPATH=str(SRC_DIR))
    res = subprocess.run(cmd, cwd=str(REPO_ROOT), env=env, capture_output=True, text=True)
    return res

def test_cli_help():
    res = _run_cli(["--help"])
    assert res.returncode == 0, f"CLI help failed: {res.stderr}"
    assert "score" in res.stdout
    assert "simulate" in res.stdout

def test_cli_score_cohort_b(tmp_path):
    test_csv = tmp_path / "cohort_b_test.csv"
    out_csv = tmp_path / "cohort_b_scored.csv"
    
    # Create sample data
    df = pd.DataFrame([{
        "Student_ID": "TEST_001",
        "Age": 21,
        "Gender": "Male",
        "Education_Level": "University",
        "Daily_Social_Media_Hours": 4.0,
        "Daily_AI_Tool_Usage_Hours": 2.0,
        "Sleep_Hours": 7.0,
        "Physical_Activity_Hours": 1.5,
        "Physical_Health_Score": 85.0
    }])
    df.to_csv(test_csv, index=False)
    
    res = _run_cli([
        "score",
        "--cohort", "b",
        "--input", str(test_csv),
        "--output", str(out_csv)
    ])
    assert res.returncode == 0, f"CLI score failed: {res.stderr}"
    assert out_csv.exists()
    
    df_out = pd.read_csv(out_csv)
    assert "predicted_mental_health_score" in df_out.columns
    assert "assigned_phenotype" in df_out.columns
    assert len(df_out) == 1

def test_cli_simulate(tmp_path):
    out_csv = tmp_path / "sim_output.csv"
    res = _run_cli([
        "simulate",
        "--weeks", "8",
        "--shield",
        "--output", str(out_csv)
    ])
    assert res.returncode == 0, f"CLI simulate failed: {res.stderr}"
    assert out_csv.exists()
    
    df_sim = pd.read_csv(out_csv)
    assert len(df_sim) == 8
    assert "Cumulative_Sleep_Debt_Hours" in df_sim.columns


def test_cli_enforces_checksum_verification(tmp_path, monkeypatch):
    import json
    import shutil
    from dlsm import cli as dlsm_cli

    models_copy = tmp_path / "models"
    shutil.copytree(REPO_ROOT / "artifacts/models", models_copy)
    # Tamper with recorded checksum for Cohort B DLL extractor
    checksums_path = models_copy / "checksums.json"
    checksums = json.loads(checksums_path.read_text(encoding="utf-8"))
    checksums["dll_extractor_b.pkl"] = "0" * 64
    checksums_path.write_text(json.dumps(checksums), encoding="utf-8")

    test_csv = tmp_path / "cohort_b_test.csv"
    out_csv = tmp_path / "cohort_b_scored.csv"
    pd.DataFrame([{
        "Student_ID": "TEST_002",
        "Age": 21,
        "Gender": "Male",
        "Education_Level": "University",
        "Daily_Social_Media_Hours": 4.0,
        "Daily_AI_Tool_Usage_Hours": 2.0,
        "Sleep_Hours": 7.0,
        "Physical_Activity_Hours": 1.5,
        "Physical_Health_Score": 85.0
    }]).to_csv(test_csv, index=False)

    monkeypatch.setattr(dlsm_cli, "MODELS_DIR", models_copy)
    with pytest.raises(ValueError, match="Security Alert: Checksum mismatch"):
        dlsm_cli.score_cohort_b(test_csv, out_csv)


def test_cross_version_sklearn_preprocessor_fallback(monkeypatch):
    from dlsm.features.engineer import DatasetBFeatureEngineer
    from dlsm.models import pipeline as dlsm_pipeline

    fe = DatasetBFeatureEngineer()
    models_dir = REPO_ROOT / "artifacts/models"
    dll = dlsm_pipeline.load_or_fit_dll("b", fe, models_dir)

    real_load_pickle = dlsm_pipeline.load_pickle

    def fake_load_pickle(path):
        if Path(path).name == "preprocessor_dataset_b.pkl":
            raise AttributeError("Can't get attribute '_RemainderColsList' on <module 'sklearn.compose._column_transformer'>")
        return real_load_pickle(path)

    monkeypatch.setattr(dlsm_pipeline, "load_pickle", fake_load_pickle)
    prep = dlsm_pipeline.load_or_fit_preprocessor("b", fe, dll, models_dir)

    sample = fe.transform(pd.DataFrame([{
        "Student_ID": "TEST_003",
        "Age": 21,
        "Gender": "Male",
        "Education_Level": "University",
        "Daily_Social_Media_Hours": 4.0,
        "Daily_AI_Tool_Usage_Hours": 2.0,
        "Sleep_Hours": 7.0,
        "Physical_Activity_Hours": 1.5,
        "Physical_Health_Score": 85.0
    }]))
    transformed = prep.transform(dll.transform(sample))
    assert transformed.shape == (1, 18)

    def fake_tampered_pickle(path):
        raise ValueError("Security Alert: Checksum mismatch")

    monkeypatch.setattr(dlsm_pipeline, "load_pickle", fake_tampered_pickle)
    with pytest.raises(ValueError, match="Security Alert: Checksum mismatch"):
        dlsm_pipeline.load_or_fit_preprocessor("b", fe, dll, models_dir)
