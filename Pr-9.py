import pandas as pd
import matplotlib.pyplot as plt


def main():
    df = None
    fig = None

    while True:
        print("\n Data Analysis & Visualization Program ")
        print("Please select an option:")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Perform DataFrame Operations")
        print("4. Handle Missing Data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save Visualization")
        print("8. Exit")
        print("-----------")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n== Load Dataset ==")
            path = input("Enter the path of the dataset (CSV file): ").strip()
            try:
                df = pd.read_csv(path)
                print("Dataset loaded successfully.")
            except Exception as e:
                print("Error loading dataset:", e)

        elif choice == "2":
            if df is None:
                print("Please load a dataset first.")
                continue
            print("\n== Explore Data ==")
            print("1. Display the first 5 rows")
            print("2. Display the last 5 rows")
            print("3. Display column names")
            print("4. Display data types")
            print("5. Display basic info")
            sub = input("Enter your choice: ").strip()
            if sub == "1":
                print(df.head())
            elif sub == "2":
                print(df.tail())
            elif sub == "3":
                print(list(df.columns))
            elif sub == "4":
                print(df.dtypes)
            elif sub == "5":
                df.info()

        elif choice == "3":
            if df is None:
                print("Please load a dataset first")
                continue
            print("\n== DataFrame Operations ==")
            print("1. Filter rows by column value")
            print("2. Sort by column")
            print("3. Groupby mean")
            sub = input("Enter your choice: ").strip()
            col = input("Enter column name: ").strip()
            if sub == "1" and col in df.columns:
                val = input("Enter value to match: ").strip()
                print(df[df[col].astype(str) == val])
            elif sub == "2" and col in df.columns:
                print(df.sort_values(by=col))
            elif sub == "3" and col in df.columns:
                num_col = input("Enter numeric column name: ").strip()
                if num_col in df.columns:
                    print(df.groupby(col)[num_col].mean())

        elif choice == "4":
            if df is None:
                print("Please load a dataset first.")
                continue
            print("\n== Handle Missing Data ==")
            print("1. Display rows with missing values")
            print("2. Fill missing values with mean")
            print("3. Drop rows with missing values")
            print("4. Replace missing values with a specific value")
            sub = input("Enter your choice: ").strip()
            if sub == "1":
                missing = df[df.isnull().any(axis=1)]
                if missing.empty:
                    print("No missing values found in the dataset.")
                else:
                    print(missing)
            elif sub == "2":
                num_cols = df.select_dtypes(include="number").columns
                df[num_cols] = df[num_cols].fillna(df[num_cols].mean())
                print("Missing numeric values filled with mean.")
            elif sub == "3":
                df = df.dropna()
                print("Rows with missing values dropped")
            elif sub == "4":
                val = input("Enter replacement value: ").strip()
                df = df.fillna(val)
                print("Missing values replaced")

        elif choice == "5":
            if df is None:
                print("Please load a dataset first.")
                continue
            print("\n== Descriptive Statistics ==")
            print(df.describe(include="all"))

        elif choice == "6":
            if df is None:
                print("Please load a dataset first")
                continue
            print("\n== Data Visualization ==")
            print("1. Bar Plot")
            print("2. Line Plot")
            print("3. Scatter Plot")
            print("4. Pie Chart")
            print("5. Histogram")
            print("6. Stack Plot")
            sub = input("Enter your choice: ").strip()

            fig, ax = plt.subplots()
            if sub == "1":
                x = input("Enter x-axis column name: ").strip()
                y = input("Enter y-axis column name: ").strip()
                ax.bar(df[x], df[y])
                ax.set_xlabel(x)
                ax.set_ylabel(y)
            elif sub == "2":
                x = input("Enter x-axis column name: ").strip()
                y = input("Enter y-axis column name: ").strip()
                ax.plot(df[x], df[y])
                ax.set_xlabel(x)
                ax.set_ylabel(y)
            elif sub == "3":
                x = input("Enter x-axis column name: ").strip()
                y = input("Enter y-axis column name: ").strip()
                print("Generating scatter plot...")
                ax.scatter(df[x], df[y])
                ax.set_xlabel(x)
                ax.set_ylabel(y)
            elif sub == "4":
                col = input("Enter column name for pie chart: ").strip()
                counts = df[col].value_counts()
                ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%")
            elif sub == "5":
                col = input("Enter column name for histogram: ").strip()
                ax.hist(df[col].dropna())
                ax.set_xlabel(col)
            elif sub == "6":
                x = input("Enter x-axis column name: ").strip()
                cols = input("Enter y columns separated by comma: ").split(",")
                cols = [c.strip() for c in cols if c.strip() in df.columns]
                ax.stackplot(df[x], [df[c] for c in cols], labels=cols)
                ax.legend(loc="upper left")
            else:
                print("Invalid visualization choice")
                continue

            plt.tight_layout()
            plt.show(block=False)
            print("Plot displayed successfully")

        elif choice == "7":
            if fig is None:
                print("No visualization to save yet")
                continue
            print("\n== Save Visualization ==")
            filename = input("Enter file name to save the plot (e.g., scatter_plot.png): ").strip()
            fig.savefig(filename)
            print(f"Visualization saved as {filename} successfully")

        elif choice == "8":
            print("Exiting the program. Goodbye.")
            break

        else:
            print("Invalid choice. Try again.")


if _name_ == "main":
    main()
