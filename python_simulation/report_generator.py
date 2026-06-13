import pandas as pd
from fpdf import FPDF

def generate_report():

    df = pd.read_csv("data/vehicle_history.csv")

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=12)

    pdf.cell(
        200,
        10,
        txt="Vehicle Tracking Report",
        ln=True,
        align="C"
    )

    for index, row in df.iterrows():

        text = f"{row['Timestamp']} | {row['Latitude']} | {row['Longitude']} | {row['Speed']} | {row['Alert']}"

        pdf.cell(
            200,
            10,
            txt=text,
            ln=True
        )

    pdf.output("outputs/location_report.pdf")

    print("PDF Generated Successfully")

if __name__ == "__main__":
    generate_report()