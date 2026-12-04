from pathlib import Path
from typing import Callable, List, Dict, Any
import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.dummy import DummyRegressor, DummyClassifier
from sklearn.linear_model import Ridge, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from xgboost import XGBRegressor, XGBClassifier
from dlsm.utils.helpers import load_pickle, setup_logger

logger = setup_logger("dlsm.models.pipeline")

def build_preprocessing_pipeline(
    numeric_features: List[str],
    categorical_features: List[str]
) -> ColumnTransformer:
    """Encapsulates scaling and encoding inside an isolated transformer to prevent data leakage (RULE-006)."""
    transformers = []
    if numeric_features:
        transformers.append(
            ("num", StandardScaler(), numeric_features)
        )
    if categorical_features:
        transformers.append(
            ("cat", OneHotEncoder(drop="first", handle_unknown="ignore", sparse_output=False), categorical_features)
        )
    return ColumnTransformer(transformers=transformers, remainder="drop")

def get_regression_model(model_type: str, random_state: int = 42):
    if model_type == "baseline":
        return DummyRegressor(strategy="mean")
    elif model_type == "ridge":
        return Ridge(alpha=1.0, random_state=random_state)
    elif model_type == "random_forest":
        return RandomForestRegressor(n_estimators=100, max_depth=8, random_state=random_state, n_jobs=-1)
    elif model_type == "xgboost":
        return XGBRegressor(n_estimators=150, max_depth=5, learning_rate=0.05, subsample=0.8, random_state=random_state, n_jobs=-1)
    else:
        raise ValueError(f"Unknown regression model type: {model_type}")

def get_classification_model(model_type: str, random_state: int = 42):
    if model_type == "baseline":
        return DummyClassifier(strategy="most_frequent")
    elif model_type == "logistic":
        return LogisticRegression(C=1.0, max_iter=1000, random_state=random_state)
    elif model_type == "random_forest":
        return RandomForestClassifier(n_estimators=100, max_depth=8, random_state=random_state, n_jobs=-1)
    elif model_type == "xgboost":
        return XGBClassifier(n_estimators=150, max_depth=5, learning_rate=0.05, subsample=0.8, random_state=random_state, n_jobs=-1, eval_metric="mlogloss")
    else:
        raise ValueError(f"Unknown classification model type: {model_type}")


COHORT_ARTIFACT_SPECS: Dict[str, Dict[str, Any]] = {
    "a": {
        "dll_filename": "dll_extractor_a.pkl",
        "prep_filename": "preprocessor_dataset_a.pkl",
        "digital_cols": [
            "bedtime_phone_minutes",
            "screen_brightness_pct",
            "bedtime_intensity_index",
            "arousal_weighted_bedtime_exposure",
        ],
        "num_cols": [
            "age", "bedtime_phone_minutes", "screen_brightness_pct", "blue_light_filter_active",
            "caffeine_post_5pm_mg", "physical_activity_min", "sleep_latency_min",
            "total_sleep_hours", "deep_sleep_pct", "rem_sleep_pct", "morning_alarm_snoozes",
            "bedtime_intensity_index", "screen_to_sleep_ratio", "sleep_architecture_efficiency",
            "cognitive_arousal_weight", "arousal_weighted_bedtime_exposure", "sleep_latency_ratio",
            "caffeine_screen_interaction", "brightness_screen_interaction", "screen_sleep_interaction",
            "digital_lifestyle_load",
        ],
        "cat_cols": ["gender", "occupation_type", "chronotype", "primary_bedtime_app"],
    },
    "b": {
        "dll_filename": "dll_extractor_b.pkl",
        "prep_filename": "preprocessor_dataset_b.pkl",
        "digital_cols": [
            "Daily_Social_Media_Hours",
            "Daily_AI_Tool_Usage_Hours",
            "total_digital_hours",
            "screen_to_sleep_ratio",
        ],
        "num_cols": [
            "Age", "Daily_Social_Media_Hours", "Daily_AI_Tool_Usage_Hours", "Sleep_Hours",
            "Physical_Activity_Hours", "total_digital_hours", "digital_composition_ratio",
            "screen_to_sleep_ratio", "active_buffer_ratio", "sleep_deficit_hours",
            "social_sleep_interaction", "ai_sleep_interaction", "social_physical_interaction",
            "digital_lifestyle_load",
        ],
        "cat_cols": ["Gender", "Education_Level"],
    },
}


def _load_cohort_raw_df(cohort: str) -> pd.DataFrame:
    from dlsm.data.loader import load_dataset_a, load_dataset_b
    loaders: Dict[str, Callable[[], pd.DataFrame]] = {
        "a": load_dataset_a,
        "b": load_dataset_b,
    }
    if cohort not in loaders:
        raise ValueError(f"Unsupported cohort '{cohort}'. Expected 'a' or 'b'.")
    return loaders[cohort]()


def _try_load_pickle_with_fallback(path: Path, fit_fn: Callable[[], Any]) -> Any:
    """Load pickled estimator after SHA-256 verification; fall back on sklearn version skew."""
    if path.exists():
        try:
            return load_pickle(path)
        except ValueError:
            # Always propagate SHA-256 checksum mismatches or security alerts.
            raise
        except (AttributeError, ModuleNotFoundError, ImportError, TypeError) as exc:
            logger.warning(
                f"Incompatible pickle artifact {path.name} ({exc}); fitting fresh transformer in-memory."
            )
    return fit_fn()


def load_or_fit_dll(cohort: str, feature_engineer: Any, models_dir: Path) -> Any:
    """Load verified DLL extractor or fit deterministically if cross-version unpickling fails."""
    if cohort not in COHORT_ARTIFACT_SPECS:
        raise ValueError(f"Unsupported cohort '{cohort}'. Expected 'a' or 'b'.")
    spec = COHORT_ARTIFACT_SPECS[cohort]

    def _fit_dll():
        from dlsm.latent.dll import LatentDLLExtractor
        df_eng = feature_engineer.transform(_load_cohort_raw_df(cohort))
        dll = LatentDLLExtractor(
            digital_feature_cols=spec["digital_cols"], n_components=2, random_state=42
        )
        dll.fit(df_eng)
        return dll

    return _try_load_pickle_with_fallback(models_dir / spec["dll_filename"], _fit_dll)


def load_or_fit_preprocessor(
    cohort: str, feature_engineer: Any, dll_extractor: Any, models_dir: Path
) -> ColumnTransformer:
    """Load verified ColumnTransformer or fit deterministically if cross-version unpickling fails."""
    if cohort not in COHORT_ARTIFACT_SPECS:
        raise ValueError(f"Unsupported cohort '{cohort}'. Expected 'a' or 'b'.")
    spec = COHORT_ARTIFACT_SPECS[cohort]

    def _fit_prep():
        df_eng = feature_engineer.transform(_load_cohort_raw_df(cohort))
        df_full = dll_extractor.transform(df_eng)
        prep = build_preprocessing_pipeline(spec["num_cols"], spec["cat_cols"])
        prep.fit(df_full)
        return prep

    return _try_load_pickle_with_fallback(models_dir / spec["prep_filename"], _fit_prep)
