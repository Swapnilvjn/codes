import gdown
from pathlib import Path

def latest_expense_backup():
    # Google Drive folder URL
    folder_url = "https://drive.google.com/drive/folders/13HjMpPaewGVNToXI3kzqoSXi1SlTenPh"

    # List files inside the folder
    files = gdown.download_folder(
        url=folder_url
    )

    if files:
        print("Files found:")
        for f in files:
            print(f)
    else:
        print("No files found.")

import pandas as pd


def _sqlite_module(use_pysqlite=False):
    if use_pysqlite:
        from pysqlite3 import dbapi2 as sqlite3
    else:
        import sqlite3
    return sqlite3


def run_with_sqlite_fallback(db_path, action):
    sqlite3 = _sqlite_module(use_pysqlite=False)
    conn = sqlite3.connect(db_path)
    try:
        return action(conn)
    except sqlite3.OperationalError as err:
        if 'no such module: fts4' in str(err).lower():
            conn.close()
            sqlite3 = _sqlite_module(use_pysqlite=True)
            conn = sqlite3.connect(db_path)
            return action(conn)
        raise
    finally:
        conn.close()


def read_sql_lite(path, table_name="TransactionItem"):
    def action(conn):
        query = f"SELECT * FROM {table_name}"
        return pd.read_sql_query(query, conn)

    df = run_with_sqlite_fallback(path, action)
    df.to_csv(table_name + ".csv", index=False)
    return df

def build_insert_query(table_name, row_data):
    columns = ', '.join(row_data.keys())
    placeholders = ', '.join(['?'] * len(row_data))
    query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
    return query, tuple(row_data.values())


def add_row_to_sqlite_db(db_path, table_name, row_data):
    """Add a new row to the specified SQLite database table.

    row_data should be a dict keyed by column name.
    """
    def action(conn):
        query, params = build_insert_query(table_name, row_data)
        conn.execute(query, params)
        conn.commit()
        return None

    run_with_sqlite_fallback(db_path, action)

add_row_to_sqlite_db("Expense Manager/2026/July/Backup_2026_07_05.expensemanager", "TransactionItem", {
    "categoryId": 1,
    "credit": 100.0,
    "dayId": 1,
    "debit": 0.0,
    "hourOfDay": 12,
    "lat": 0.0,
    "lng": 0.0,
    "merchantId": 1,
    "monthId": 1,
    "note": "Test transaction",
    "scheduleId": None,
    "subCategoryId": 1,
    "tags": "",
    "timestamp": pd.Timestamp.now().isoformat(),
    "type": "expense",
    "visible": True,
    "week": 1,
    "yearId": 2026,
    "accountId": 1,
    "changes": "",
    "id": None,  # Assuming 'id' is auto-incremented
    "lastModified": pd.Timestamp.now().isoformat(),
    "needsSync": False,
    "revision": 1
})

def add_row_to_dataframe(df, row_data):
    """Return a new DataFrame with row_data appended.

    row_data should be a dict keyed by column name.
    """
    new_row = pd.DataFrame([row_data], columns=df.columns)
    return pd.concat([df, new_row], ignore_index=True)

def get_last_index(df):
    """Return the last index of the DataFrame."""
    return df.index[-1] if not df.empty else None

# step 1 get latest backup
# latest_expense_backup()

back_folder_dir = Path(
'Expense Manager'
)

month = "july"
year = "2026"
month = month.title()
month_folder = back_folder_dir / year / month

month_file_path = month_folder / f"Backup_2026_07_05.expensemanager"

if month_file_path.exists():
    print(f"Backup file found: {month_file_path}")
    transaction_df = read_sql_lite(month_file_path, table_name="TransactionItem")
    transaction_df.to_dict('tight')['data'][-1]
    columns = transaction_df.columns.tolist()

    columns = transaction_df.to_dict('split')['columns']
    for data in transaction_df.to_dict('split')['data']:
        categoryId, credit, dayId, debit, hourOfDay, lat, lng, merchantId, monthId, note, scheduleId, subCategoryId, tags, timestamp, type, visible, week, yearId, accountId, changes, id, lastModified, needsSync, revision = transaction_df.to_dict('tight')['data'][-1][1:]
        print(data)

    def add_row_to_sql_db():
        new_row_data = {
            "categoryId": categoryId,
            "credit": credit,
            "dayId": dayId,
            "debit": debit,
            "hourOfDay": hourOfDay,
            "lat": lat,
            "lng": lng,
            "merchantId": merchantId,
            "monthId": monthId,
            "note": note,
            "scheduleId": scheduleId,
            "subCategoryId": subCategoryId,
            "tags": tags,
            "timestamp": timestamp,
            "type": type,
            "visible": visible,
            "week": week,
            "yearId": yearId,
            "accountId": accountId,
            "changes": changes,
            "id": id + 1,  # Increment the ID for the new row
            "lastModified": lastModified,
            "needsSync": needsSync,
            "revision": revision
        }
        new_transaction_df = add_row_to_dataframe(transaction_df, new_row_data)
        return new_transaction_df

    print(transaction_df)       
else:
    print(f"Backup file not found: {month_file_path}")
    print("Run the latest_expense_backup() function to download the latest backup.")
    