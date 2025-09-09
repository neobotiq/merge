import streamlit as st
import pandas as pd
import io
import zipfile
import time
import os

# ---------------------- File Reading ----------------------
def read_file(uploaded_file):
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file, low_memory=False)
        elif uploaded_file.name.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(uploaded_file)
        elif uploaded_file.name.endswith('.xlsb'):
            import pyxlsb
            df = pd.read_excel(uploaded_file, engine='pyxlsb')
        else:
            st.warning(f"Unsupported file format: {uploaded_file.name}")
            return None
        # Add source filename column
        df['Source_File'] = os.path.basename(uploaded_file.name)
        return df
    except Exception as e:
        st.error(f"Error reading {uploaded_file.name}: {e}")
        return None

# ---------------------- Split Large DF ----------------------
def split_dataframe(df, max_rows=1_000_000):
    return [df[i:i + max_rows] for i in range(0, len(df), max_rows)]

# ---------------------- Excel Export ----------------------
def generate_excel_bytes(df):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, index=False)
    output.seek(0)
    return output

# ---------------------- ZIP Creator ----------------------
def create_zip(files_dict):
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "a", zipfile.ZIP_DEFLATED, False) as zip_file:
        for name, content in files_dict.items():
            zip_file.writestr(name, content.getvalue())
    zip_buffer.seek(0)
    return zip_buffer

# ---------------------- Streamlit UI ----------------------
st.set_page_config(page_title="Excel Merger Dashboard", layout="wide")
st.title("📊 Excel File Merger")
st.markdown(
    "Upload multiple Excel/CSV files and merge them into a single sheet. "
    "If the output has more than 10 lakh rows, it will split automatically into multiple files. "
    "Each row will include a `Source_File` column showing the file it came from."
)

uploaded_files = st.file_uploader(
    "📂 Upload Excel or CSV files",
    accept_multiple_files=True,
    type=['csv', 'xlsx', 'xls', 'xlsb']
)

output_files = {}

if uploaded_files:
    st.info(f"Total files uploaded: {len(uploaded_files)}")
    merged_df = pd.DataFrame()
    progress_bar = st.progress(0, text="Starting merge...")

    for i, uploaded_file in enumerate(uploaded_files):
        df = read_file(uploaded_file)
        if df is not None:
            st.markdown(f"🔄 Merging `{uploaded_file.name}` — {len(df)} rows × {len(df.columns)} columns")
            merged_df = pd.concat([merged_df, df], ignore_index=True)
        progress_bar.progress((i + 1) / len(uploaded_files), text=f"Merged {i + 1} of {len(uploaded_files)} files")

    if not merged_df.empty:
        st.subheader("✅ Merge Summary")
        st.write(f"Total Rows After Merge: {len(merged_df)}")

        chunks = split_dataframe(merged_df)

        # Show Export Progress
        st.subheader("📤 Exporting Merged Files")
        export_progress = st.progress(0, text="Starting export...")
        export_status = st.empty()
        start_time = time.time()

        for idx, chunk in enumerate(chunks):
            export_status.markdown(f"📝 Exporting `merged_output_part_{idx+1}.xlsx` with {len(chunk)} rows")
            excel_bytes = generate_excel_bytes(chunk)
            output_files[f"merged_output_part_{idx+1}.xlsx"] = excel_bytes
            export_progress.progress((idx + 1) / len(chunks), text=f"Exported {idx + 1} of {len(chunks)} files")

        total_time = time.time() - start_time
        export_status.markdown(f"✅ Export complete in **{total_time:.1f} seconds**")

        if output_files:
            st.subheader("📥 Download Merged Files")
            for name, content in output_files.items():
                st.download_button(
                    label=f"💾 Download {name}",
                    data=content,
                    file_name=name,
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

            zip_buffer = create_zip(output_files)
            st.download_button(
                label="📦 Download All as ZIP",
                data=zip_buffer,
                file_name="merged_outputs.zip",
                mime="application/zip"
            )
        else:
            st.warning("No output files were generated.")
    else:
        st.error("❌ No valid data found to merge. Please upload proper files.")
