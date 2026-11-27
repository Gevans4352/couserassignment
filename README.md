# ⋆ Largest Banks ETL Pipeline ⋆
 
A Python ETL (Extract, Transform, Load) project that builds a list of the top 10 largest banks in the world ranked by market capitalization, converts each value into multiple currencies, and stores the results as both a CSV file and a SQLite database table.
 
This project was completed as the final assignment of the IBM Python Project for Data Engineering course.
 
## ✦ Project Scenario
 
A multinational firm needs a compiled list of the top 10 largest banks by market capitalization (in billion USD). The data must be transformed to show market capitalization in USD, GBP, EUR and INR using exchange rates supplied in a CSV file. The processed table is saved locally as a CSV and as a database table, so managers in different offices can query it and read the values in their own currency.
 
## ✦ Features
 
✦ Scrapes the "By market capitalization" table from an archived Wikipedia page  
✦ Converts market capitalization into GBP, EUR and INR, rounded to 2 decimal places  
✦ Saves the final table to a CSV file  
✦ Loads the final table into a SQLite database  
✦ Runs office-specific SQL queries for London, Berlin and New Delhi  
✦ Logs the progress of every stage with timestamps  
 
## ✦ Tech Stack
 
✦ Python 3  
✦ pandas  
✦ NumPy  
✦ requests  
✦ BeautifulSoup4  
✦ SQLite3 (included with Python)  
 
## ✦ Project Structure
 
```
.
├── banks_project.py          # Main ETL script
├── exchange_rate.csv         # Exchange rates used for conversion
├── Largest_banks_data.csv    # Output: final transformed table
├── Banks.db                  # Output: SQLite database
├── code_log.txt              # Output: log of the ETL run
├── screenshots/              # Submission screenshots (optional)
└── README.md
```
 
## ✦ Data Sources
 
✦ Bank data: archived copy of the Wikipedia page "List of largest banks"  
    `https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks`
✦ Exchange rates: CSV provided by the course  
    `https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-PY0221EN-Coursera/labs/v2/exchange_rate.csv`
 
The script downloads `exchange_rate.csv` automatically if it is not already in the project folder.
 
## ✦ How It Works
 
### ⟡ 1. Extract
 
`extract(url, table_attribs)` requests the archived page with a browser-style User-Agent header, finds the table whose header mentions market capitalization, and reads each row into a pandas DataFrame with these columns:
 
| Column | Description |
| --- | --- |
| Name | Bank name |
| MC_USD_Billion | Market capitalization in billion USD |
 
### ⟡ 2. Transform
 
`transform(df, csv_path)` reads the exchange rates from the CSV into a dictionary and adds three new columns, each rounded to 2 decimal places:
 
| Column | Description |
| --- | --- |
| MC_GBP_Billion | Market capitalization in billion GBP |
| MC_EUR_Billion | Market capitalization in billion EUR |
| MC_INR_Billion | Market capitalization in billion INR |
 
### ⟡ 3. Load
 
✦ `load_to_csv(df, output_path)` writes the final table to `Largest_banks_data.csv`.  
✦ `load_to_db(df, sql_connection, table_name)` writes the final table to the `Largest_banks` table in `Banks.db`.  
 
### ⟡ 4. Query
 
`run_query(query_statement, sql_connection)` runs a SQL statement against the database and prints the result. The following queries are run at the end of the script:
 
```sql
-- London office
SELECT Name, MC_GBP_Billion FROM Largest_banks;
 
-- Berlin office
SELECT Name, MC_EUR_Billion FROM Largest_banks;
 
-- New Delhi office
SELECT Name, MC_INR_Billion FROM Largest_banks;
```
 
### ⟡ 5. Logging
 
`log_progress(message)` appends a timestamped entry to `code_log.txt` at each stage: preliminaries, extraction, transformation, saving to CSV, opening the database connection, loading to the database, running queries, and closing the connection.
 
## ✦ Getting Started
 
### ⟡ Prerequisites
 
✦ Python 3.8 or newer  
✦ An internet connection (to fetch the web page and the exchange rate file)  
 
### ⟡ Installation
 
1. Clone the repository:
```bash
git clone https://github.com/your-username/largest-banks-etl.git
cd largest-banks-etl
```
 
2. Install the dependencies:
```bash
python -m pip install pandas numpy requests beautifulsoup4
```
 
### ⟡ Running the Project
 
```bash
python banks_project.py
```
 
On Windows you can also use:
 
```bash
py banks_project.py
```
 
After the run finishes, the project folder will contain `Largest_banks_data.csv`, `Banks.db` and `code_log.txt`. The extracted table, the transformed table and the three query results are printed in the terminal.
 
## ✦ Sample Log Output
 
Each run writes entries in this format:
 
```
2026-Nov-27-10:15:02 : Preliminaries complete. Initiating ETL process
2026-Nov-27-10:15:05 : Data extraction complete. Initiating Transformation process
2026-Nov-27-10:15:05 : Data transformation complete. Initiating Loading process
2026-Nov-27-10:15:05 : Data saved to CSV file
2026-Nov-27-10:15:05 : SQL Connection initiated
2026-Nov-27-10:15:05 : Data loaded to Database as a table, Executing queries
2026-Nov-27-10:15:05 : Process Complete
2026-Nov-27-10:15:05 : Server Connection closed
```
 
The log file is appended to on every run, so delete `code_log.txt` before a run if you want a clean log.
 
## ✦ Troubleshooting
 
✦ **No module named pandas**: the libraries were installed for a different Python than the one running the script. Use `python -m pip install ...` so they install to the same interpreter.  
✦ **SSL certificate error during pip install**: check that your computer's date, time and time zone are correct, then try again.  
✦ **IndexError or "Couldn't find the market cap table"**: the page request may have been blocked or rate limited. Check the printed status code, wait a few minutes, and run the script again.  
 
## ✦ Learning Outcomes
 
✦ Web scraping with requests and BeautifulSoup  
✦ Data transformation with pandas and NumPy  
✦ Writing data to CSV files and SQLite databases  
✦ Running SQL queries from Python  
✦ Structuring an ETL pipeline into reusable functions  
✦ Logging pipeline progress with timestamps  
 
## ✦ Acknowledgements
 
Course: IBM Python Project for Data Engineering, offered through Coursera.
 