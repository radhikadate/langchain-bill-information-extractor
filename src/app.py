import streamlit as st
from helper import *

def main():
    st.set_page_config(page_title="Bill Extractor")
    st.title("Bill Extractor AI Assistant ")
    pass

    #upload bills
    pdf_files = st.file_uploader("Upload your bills in PDF format only",
                                type=["pdf"], accept_multiple_files=True)
    extract_button = st.button("Extract Bill Data")
    
    if extract_button:
        with st.spinner("Extracting Data..."):
            data_frame = create_docs(pdf_files)
            st.write(data_frame.head())
            data_frame["Amount"] = data_frame["Amount"].astype(float)
            st.write("Average bill amount: ", data_frame["Amount"].mean())
            
            #convert to csv
            convert_to_csv = data_frame.to_csv(index=False).encode("utf-8")
            
            st.download_button("Download data as CSV", 
                               convert_to_csv, "bill_data.csv", "text/csv", key="download-csv")
            
            st.success("Success !")

if __name__ == "__main__":
    main()