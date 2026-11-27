import sqlite3
from datetime import datetime

import numpy as np
import pandas as pd
import requests
from bs4 import BeautifulSoup

DATA_URL = "https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks"
EXCHANGE_RATE_CSV = "./exchange_rate.csv"
EXCHANGE_RATE_URL = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-PY0221EN-Coursera/labs/v2/exchange_rate.csv"
TABLE_ATTRIBS = ["Name", "MC_USD_Billion"]
OUTPUT_CSV_PATH = "./Largest_banks_data.csv"
DB_NAME = "Banks.db"
TABLE_NAME = "Largest_banks"
LOG_FILE = "code_log.txt"


def log_progress(message):
    timestamp_format = "%Y-%h-%d-%H:%M:%S"
    now = datetime.now().strftime(timestamp_format)
    with open(LOG_FILE, "a") as f:
        f.write(f"{now} : {message}\n")


def extract(url, table_attribs):
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    response = requests.get(url, headers=headers, timeout=60)
    print("Status code:", response.status_code)
    soup = BeautifulSoup(response.text, "html.parser")
    df = pd.DataFrame(columns=table_attribs)

    # Find the table whose header mentions market capitalization
    target = None
    for table in soup.find_all("table"):
        header_text = table.get_text(" ", strip=True)[:200].lower()
        if "market cap" in header_text:
            target = table
            break

    if target is None:
        raise ValueError("Couldn't find the market cap table. Status code was " + str(response.status_code))

    for row in target.find_all("tr"):
        col = row.find_all("td")
        if len(col) >= 3:
            name = col[1].get_text(strip=True)
            mc = float(col[2].get_text(strip=True).replace(",", ""))
            new_row = pd.DataFrame({"Name": [name], "MC_USD_Billion": [mc]})
            df = pd.concat([df, new_row], ignore_index=True)
    return df

def transform(df, csv_path):
    rates_df = pd.read_csv(csv_path)
    rates = rates_df.set_index("Currency").to_dict()["Rate"]
    df["MC_GBP_Billion"] = [np.round(x * rates["GBP"], 2) for x in df["MC_USD_Billion"]]
    df["MC_EUR_Billion"] = [np.round(x * rates["EUR"], 2) for x in df["MC_USD_Billion"]]
    df["MC_INR_Billion"] = [np.round(x * rates["INR"], 2) for x in df["MC_USD_Billion"]]
    return df


def load_to_csv(df, output_path):
    df.to_csv(output_path, index=False)


def load_to_db(df, sql_connection, table_name):
    df.to_sql(table_name, sql_connection, if_exists="replace", index=False)


def run_query(query_statement, sql_connection):
    print(query_statement)
    query_output = pd.read_sql(query_statement, sql_connection)
    print(query_output)
    return query_output


if __name__ == "__main__":
    try:
        open(EXCHANGE_RATE_CSV).close()
    except FileNotFoundError:
        with open(EXCHANGE_RATE_CSV, "wb") as f:
            f.write(requests.get(EXCHANGE_RATE_URL).content)

    log_progress("Preliminaries complete. Initiating ETL process")

    df = extract(DATA_URL, TABLE_ATTRIBS)
    log_progress("Data extraction complete. Initiating Transformation process")
    print(df)

    df = transform(df, EXCHANGE_RATE_CSV)
    log_progress("Data transformation complete. Initiating Loading process")
    print(df)

    load_to_csv(df, OUTPUT_CSV_PATH)
    log_progress("Data saved to CSV file")

    conn = sqlite3.connect(DB_NAME)
    log_progress("SQL Connection initiated")

    load_to_db(df, conn, TABLE_NAME)
    log_progress("Data loaded to Database as a table, Executing queries")

    run_query(f"SELECT Name, MC_GBP_Billion FROM {TABLE_NAME}", conn)
    run_query(f"SELECT Name, MC_EUR_Billion FROM {TABLE_NAME}", conn)
    run_query(f"SELECT Name, MC_INR_Billion FROM {TABLE_NAME}", conn)
    log_progress("Process Complete")

    conn.close()
    log_progress("Server Connection closed")