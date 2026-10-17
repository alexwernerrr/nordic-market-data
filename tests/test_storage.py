import json
import sqlite3
from pathlib import Path

import pandas as pd

from nordic_data.paths import PROJECT_ROOT
from nordic_data.riksbank import json_to_df_parser
from nordic_data.storage import create_table, load_observations, save_observations

TEST_DATA_DIR = Path(PROJECT_ROOT / "tests" / "data")


def test_create_tables(tmp_path):

    create_table(tmp_path / "test.db")
    create_table(tmp_path / "test.db")
    
    connection = sqlite3.connect(tmp_path / "test.db")
    cursor = connection.cursor()
    
    name = cursor.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    
    assert ("observations",) in name, "No table called 'observations'"
    
    connection.close()


def test_load_observations(tmp_path):

    create_table(tmp_path / "test.db")

    with open(TEST_DATA_DIR / "riksbank_policy_rate.json", "r") as f:
        riksbank_sample_policy_rate = json.load(f)
    
    policy_rate_df = json_to_df_parser(riksbank_sample_policy_rate)

    # We need to call save_observations twice to check that duplicate data isn't stored
    save_observations(tmp_path / "test.db", "SECBREPOEFF", policy_rate_df)
    save_observations(tmp_path / "test.db", "SECBREPOEFF", policy_rate_df)
    loaded = load_observations(tmp_path / "test.db", "SECBREPOEFF")

    pd.testing.assert_frame_equal(policy_rate_df, loaded), "Input df isn't same as output df"
