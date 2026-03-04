import pandas as pd

try:
    df = pd.read_excel("students.xlsx")   # Excel file
    print(df)

except FileNotFoundError:
    print("❌ Error: Excel file not found.")

except ValueError:
    print("❌ Error: Sheet name or file format issue.")

except Exception as e:
    print("❌ Unexpected error:", e)

else:
    print("✅ File read successfully.")

finally:
    print("✔ Execution finished.")
