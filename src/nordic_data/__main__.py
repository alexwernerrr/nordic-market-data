import datetime as dt

from nordic_data.paths import DATA_DIR, DB_PATH
from nordic_data.riksbank import json_to_df_parser, riksbank_data_fetch
from nordic_data.storage import create_table, save_observations


def main() -> None:
    
    DATA_DIR.mkdir(exist_ok=True)
    
    create_table(DB_PATH)
    
    # This is usefull so that todays date doesn't need to be manually hard coded
    todays_date = str(dt.date.today())
    date_one_month_ago = str(dt.date.today() - dt.timedelta(days=30))
    
    policy_rate_observation = riksbank_data_fetch("SECBREPOEFF", date_one_month_ago, todays_date)
    policy_rate_df = json_to_df_parser(policy_rate_observation)

    save_observations(DB_PATH, "SECBREPOEFF", policy_rate_df)

    

if __name__ == "__main__":
    main()
