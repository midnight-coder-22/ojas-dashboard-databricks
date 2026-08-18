# Databricks notebook source
# MAGIC %pip install gspread google-auth pandas

# COMMAND ----------

# MAGIC %md
# MAGIC ### Importing wos

# COMMAND ----------

import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets"
]

creds = Credentials.from_service_account_file(
    "/Workspace/Users/ojast401@gmail.com/Ojas Aviation Dashboard/ojas-aviation-b5d1f618e25f.json",
    scopes=SCOPES
)

client = gspread.authorize(creds)

# COMMAND ----------

# Open sheet

spreadsheet = client.open_by_key(
    "1tpNz2PpS6o6JtSzQC9oF___sJQMyH2z7AdDna-41TXw"
)

worksheets = spreadsheet.worksheets()

# for ws in worksheets:
#     print(ws.title)

# Open WOS
wos = spreadsheet.worksheet("Sheet1")

# Read records
records = wos.get_all_records()

# COMMAND ----------

import pandas as pd

wos_df = pd.DataFrame(records)

print(wos_df.head())
print(wos_df.shape)

print(wos_df.columns.tolist())

wos_df.info()

print(wos_df.head())

# COMMAND ----------

# MAGIC %md 
# MAGIC ### Importing ows

# COMMAND ----------

ows_spreadsheet = client.open_by_key(
    "1NeS37Uj_RQyFbelF6qKLZVx4DTb3sz8QnAR05EYO6QY"
)

ows = ows_spreadsheet.worksheet("Sheet1")

ows_records = ows.get_all_records()

ows_df = pd.DataFrame(ows_records)

print(ows_df.head())
print(ows_df.shape)

print(ows_df.columns.tolist())

ows_df.info()

# COMMAND ----------

# MAGIC %md
# MAGIC ###  Importing Flags

# COMMAND ----------

flag_spreadsheet = client.open_by_key(
    "1tNsbgjXoN0BacOEpodUjeQfG_nV2beuw90P9SDbVzCo"
)

flag = flag_spreadsheet.worksheet("Sheet1")

flag_records = flag.get_all_records()

flag_df = pd.DataFrame(flag_records)

print(flag_df.head())
print(flag_df.shape)

print(flag_df.columns.tolist())

flag_df.info()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Import Userinfo

# COMMAND ----------

ui_spreadsheet = client.open_by_key(
    "1Dp50MqbW_xRNFqyd1tNBqHlidlgPfAKihTHjfTWe2jA"
)

ui = ui_spreadsheet.worksheet("Sheet1")

ui_records = ui.get_all_records()

ui_df = pd.DataFrame(ui_records)

print(ui_df.head())
print(ui_df.shape)

print(ui_df.columns.tolist())

ui_df.info()