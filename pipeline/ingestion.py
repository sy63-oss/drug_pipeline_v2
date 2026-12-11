import logging
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)


def read_csv(path: Path) -> pd.DataFrame:
    """Lit un CSV en gardant toutes les valeurs comme texte brut."""
    df = pd.read_csv(
        path,
        dtype=str,
        keep_default_na=False,
        encoding="utf-8",
    )
    logger.info("%s : %d lignes", path.name, len(df))
    return df
