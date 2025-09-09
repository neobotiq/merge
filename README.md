📊 Excel File Merger (Streamlit App)
Merge multiple Excel/CSV files in seconds — no coding required!
🚀 Overview

This Streamlit app helps you upload multiple Excel or CSV files and merge them into a single dataset.
It automatically:

Reads .csv, .xlsx, .xls, and .xlsb files

Adds a Source_File column so you know where each row came from

Handles large files with millions of rows by splitting the output into multiple parts (each ≤ 10 lakh rows)

Lets you download results as individual Excel files or a single ZIP

✨ Features

📂 Upload multiple files at once

🔄 Automatic merging into one dataset

🧩 Splitting logic for big outputs (> 1M rows)

⏱️ Progress indicators during merge & export

💾 Download options: Excel or ZIP

🖥️ Demo

👉 Live App on Streamlit Community Cloud
    **https://merge-it.streamlit.app/**

📖 How to Use

Open the app in your browser.

Upload one or more .csv, .xlsx, .xls, or .xlsb files.

Wait for the merge to complete (progress bar will update).

Download your results as:

Individual merged Excel files (merged_output_part_X.xlsx)

Or a single ZIP (merged_outputs.zip)

⚙️ Tech Stack

Streamlit
 for the interactive UI

Pandas
 for data handling

XlsxWriter
 for Excel exports

📦 Installation (Run Locally)
# Clone repo
git clone https://github.com/yourusername/excel-merger.git
cd excel-merger

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run merge2.py

📝 Requirements

Python 3.8+

Libraries: streamlit, pandas, xlsxwriter, pyxlsb

💡 Use Cases

Combining multiple sales reports

Merging monthly MIS data

Consolidating survey results

Handling very large Excel files without Excel crashes

📜 License

MIT License — free to use and modify.
