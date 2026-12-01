import pandas as pd
import os
import glob

def run_validation():
    # Get the directory where this script is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Search for the CSV file in this folder, parent folders, etc.
    search_patterns = [
        os.path.join(current_dir, 'books*.csv'),
        os.path.join(os.path.dirname(current_dir), 'books*.csv'),
        os.path.join(os.path.dirname(os.path.dirname(current_dir)), 'books*.csv'),
        os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(current_dir))), 'books*.csv')
    ]
    
    csv_file = None
    for pattern in search_patterns:
        found = glob.glob(pattern)
        if found:
            csv_file = found[0]
            break
            
    if not csv_file:
        print("❌ ERROR: Could not find books.csv anywhere near the script.")
        return

    print(f"✅ Found data file at: {csv_file}\n")

    # Load into Pandas
    try:
        df = pd.read_csv(csv_file)
        print("🎉 SUCCESS: File loaded cleanly into Pandas!")
        
        # --- Print Validation Report ---
        print("\n--- VALIDATION REPORT ---")
        print(f"Total records collected: {len(df)}")
        print(f"Data shape (Rows, Columns): {df.shape}")
        print(f"Columns: {df.columns.tolist()}")
        
        print("\nData Types:")
        print(df.dtypes)
        
        print("\nMissing Values per column:")
        print(df.isnull().sum())
        
        print("\nFirst 3 rows of data:")
        print(df.head(3))
        
        if len(df) >= 100:
            print("\n✅ PASS: Requirement met (At least 100 records collected).")
        else:
            print("\n❌ FAIL: You have fewer than 100 records.")

    except Exception as e:
        print(f"❌ ERROR: Could not read the CSV file. Details: {e}")

if __name__ == "__main__":
    run_validation()