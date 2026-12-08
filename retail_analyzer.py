
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class RetailAnalyzer:

    def __init__(self):
        self.data = None

    # 1. Load and Clean Data
    def load_data(self, file_path):

        if not file_path.lower().endswith(".csv"):
            print("Please enter a CSV file.")
            return False

        try:
            self.data = pd.read_csv(file_path)

            print("\nDataset loaded successfully!")

            required_columns = [
                "Date", "Product", "Category",
                "Price", "Quantity Sold", "Total Sales"
            ]

            for column in required_columns:
                if column not in self.data.columns:
                    print("Missing column:", column)
                    self.data = None
                    return False

            print("\nMissing values before cleaning:")
            print(self.data.isnull().sum())

            # Convert data types
            self.data["Date"] = pd.to_datetime(
                self.data["Date"], errors="coerce"
            )

            for column in ["Price", "Quantity Sold", "Total Sales"]:
                self.data[column] = pd.to_numeric(
                    self.data[column], errors="coerce"
                )

            # Remove invalid dates
            self.data = self.data.dropna(subset=["Date"])

            # Handle missing text values
            self.data["Product"] = self.data["Product"].fillna("Unknown")
            self.data["Category"] = self.data["Category"].fillna("Unknown")

            # Handle missing numerical values
            for column in ["Price", "Quantity Sold"]:

                median_value = self.data[column].median()

                if pd.isna(median_value):
                    print("Invalid numerical data found.")
                    self.data = None
                    return False

                self.data[column] = self.data[column].fillna(median_value)

            # Remove negative values
            self.data = self.data[
                (self.data["Price"] >= 0) &
                (self.data["Quantity Sold"] >= 0)
            ].copy()

            # Calculate missing total sales
            self.data["Total Sales"] = self.data["Total Sales"].fillna(
                self.data["Price"] * self.data["Quantity Sold"]
            )

            # Remove negative total sales
            self.data = self.data[
                self.data["Total Sales"] >= 0
            ].copy()

            print("\nDataset cleaned successfully!")

            print("\nMissing values after cleaning:")
            print(self.data.isnull().sum())

            return True

        except FileNotFoundError:
            print("File not found. Please check the file name.")
            return False

        except Exception as e:
            print("Something went wrong:", e)
            self.data = None
            return False

    # 2. Calculate Metrics
    def calculate_metrics(self):

        if self.data is None or self.data.empty:
            print("Please load a valid dataset first.")
            return None

        sales_array = np.array(self.data["Total Sales"])

        total_sales = np.sum(sales_array)

        average_sales = np.mean(sales_array)

        product_sales = self.data.groupby(
            "Product"
        )["Quantity Sold"].sum()

        popular_product = product_sales.idxmax()

        daily_sales = self.data.groupby(
            "Date"
        )["Total Sales"].sum().sort_index()

        growth_rate = 0

        if len(daily_sales) > 1:

            first_sales = daily_sales.iloc[0]
            last_sales = daily_sales.iloc[-1]

            if first_sales != 0:

                growth_rate = (
                    (last_sales - first_sales) / first_sales
                ) * 100

        return {
            "Total Sales": total_sales,
            "Average Sales": average_sales,
            "Popular Product": popular_product,
            "Growth Rate": growth_rate
        }

    # 3. Filter Data
    def filter_data(self, condition):

        if self.data is None or self.data.empty:
            print("Please load a valid dataset first.")
            return None

        if condition == "category":

            category = input("Enter category name: ")

            filtered_data = self.data[
                self.data["Category"].str.lower() == category.lower()
            ]

            return filtered_data

        elif condition == "date":

            start_date = input("Enter start date (YYYY-MM-DD): ")
            end_date = input("Enter end date (YYYY-MM-DD): ")

            try:
                start_date = pd.to_datetime(start_date, errors="raise")
                end_date = pd.to_datetime(end_date, errors="raise")

                if start_date > end_date:
                    print("Start date cannot be after end date.")
                    return None

                filtered_data = self.data[
                    (self.data["Date"] >= start_date) &
                    (self.data["Date"] <= end_date)
                ]

                return filtered_data

            except (ValueError, TypeError):
                print("Invalid date format.")
                return None

        else:
            print("Invalid filtering option.")
            return None

    # 4. Display Summary
    def display_summary(self):

        metrics = self.calculate_metrics()

        if metrics is None:
            return

        print("\n========== RETAIL SALES REPORT ==========")

        print("Total Sales:", round(metrics["Total Sales"], 2))

        print("Average Sales:", round(metrics["Average Sales"], 2))

        print("Most Popular Product:", metrics["Popular Product"])

        print("Sales Growth:", round(metrics["Growth Rate"], 2), "%")

        print("Total Records:", len(self.data))

    # 5. Data Visualization
    def visualize_data(self):

        if self.data is None or self.data.empty:
            print("Please load a valid dataset first.")
            return

        # Category Sales Bar Chart
        category_sales = self.data.groupby(
            "Category"
        )["Total Sales"].sum()

        plt.figure(figsize=(8, 5))

        category_sales.plot(kind="bar")

        plt.title("Total Sales by Category")
        plt.xlabel("Category")
        plt.ylabel("Total Sales")

        plt.tight_layout()
        plt.show()

        # Daily Sales Line Chart
        daily_sales = self.data.groupby(
            "Date"
        )["Total Sales"].sum().sort_index()

        plt.figure(figsize=(8, 5))

        plt.plot(
            daily_sales.index,
            daily_sales.values,
            marker="o"
        )

        plt.title("Retail Sales Trend Over Time")
        plt.xlabel("Date")
        plt.ylabel("Total Sales")

        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.show()

        # Correlation Heatmap
        correlation_data = self.data[
            ["Price", "Quantity Sold"]
        ].corr()

        plt.figure(figsize=(6, 4))

        sns.heatmap(
            correlation_data,
            annot=True,
            cmap="coolwarm"
        )

        plt.title("Price and Quantity Correlation")

        plt.tight_layout()
        plt.show()


# Main Program

analyzer = RetailAnalyzer()

print("==========================================")
print("       RETAIL SALES ANALYZER")
print("==========================================")

file_path = input("\nEnter CSV file name: ")

loaded = analyzer.load_data(file_path)

if loaded:

    while True:

        print("\n========== MAIN MENU ==========")

        print("1. Display Sales Summary")
        print("2. Filter Data by Category")
        print("3. Filter Data by Date")
        print("4. Show Data Visualizations")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            analyzer.display_summary()

        elif choice == "2":

            result = analyzer.filter_data("category")

            if result is not None:
                print("\nFiltered Data:")
                print(result)

        elif choice == "3":

            result = analyzer.filter_data("date")

            if result is not None:
                print("\nFiltered Data:")
                print(result)

        elif choice == "4":

            analyzer.visualize_data()

        elif choice == "5":

            print("\nThank You for using Retail Sales Analyzer!")
            break

        else:

            print("Invalid choice. Please enter 1 to 5.")

else:

    print("\nProgram stopped because the dataset could not be loaded.")
