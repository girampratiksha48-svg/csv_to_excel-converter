import pandas as pd 
import sys

def cvs_to_excel(input_cvs, output_excel):
    try:
        print("Reading CSV filr..")
        df = pd.read_csv(input_cvs)

        print("Cleaning data..")
        df.fillna("N/A" , inplace=True)

        df.columns = [col.strip().lower().replace("","_") for col in df.columns]

        print("Saving to Excel file..")
        df.to_excel(output_excel, index=False)

        print("Coversion successfull!")
        print(f"Excel file saved as: {output_excel}")

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Correct format")
        print("Usage: python csv_to_excel.py <input.csv> <output.xlsx>")
    else:
         cvs_to_excel(sys.argv[1], sys.argv[2])
    

    