# main.py

import os
import subprocess

def run_script(script_path):
    print(f"\n🚀 Running: {script_path}")
    result = subprocess.run(["python", script_path], capture_output=True, text=True)

    if result.returncode == 0:
        print(f"✅ Success: {script_path}")
        print(result.stdout)
    else:
        print(f"❌ Error in: {script_path}")
        print(result.stderr)


def check_and_create_folders():
    folders = ["data", "outputs", "models"]

    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"📁 Created folder: {folder}")


def main():
    print("\n💰 AI Expense Tracker Pipeline Started\n")

    # Step 0: Ensure folders exist
    check_and_create_folders()

    # Step 1: Generate Data
    run_script("src/generate_data.py")

    # Step 2: Clean Data
    run_script("src/data_cleaning.py")

    # Step 3: EDA
    run_script("src/eda_analysis.py")

    # Step 4: Feature Engineering
    run_script("src/feature_engineering.py")

    # Step 5: Advanced Analysis
    run_script("src/advanced_analysis.py")

    # Step 6: Visualizations
    run_script("src/advanced_visuals.py")

    # Step 7: Train ML Model
    if os.path.exists("src/ml/train_model.py"):
        run_script("src/ml/train_model.py")
    else:
        print("⚠️ ML script not found, skipping model training")

    print("\n🎉 PIPELINE COMPLETED SUCCESSFULLY!")
    print("👉 Now run: streamlit run app.py")


if __name__ == "__main__":
    main()