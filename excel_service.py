import pandas as pd

def read_contacts(file_path):
    df = pd.read_excel(file_path)

    contacts = []

    for index, row in df.iterrows():
        contacts.append({
            "row_index": index,
            "name": str(row["Name"]).strip(),
            "phone": str(row["Number"]).strip(),
            "status": str(row["Status"]).strip()
        })

    return contacts, df


def update_status(df, row_index, status, file_path):
    df.at[row_index, "Status"] = status
    df.to_excel(file_path, index=False)