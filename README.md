# Retail-Sales-Data-Analyzer

A robust Python-based tool for retail data analysis. This application allows users to load CSV datasets, clean raw data, calculate key performance metrics, filter records by specific criteria, and generate insightful visualizations.

## Features

-   **Data Loading & Cleaning**: Automatically handles missing values, invalid dates, and negative entries.
-   **Metric Calculation**: Computes total sales, average transaction value, most popular products, and sales growth rates.
-   **Advanced Filtering**: Filter your retail data by specific categories or custom date ranges.
-   **Data Visualization**: Generates professional charts including:
    -   Total Sales by Category (Bar Chart)
    -   Sales Trends Over Time (Line Chart)
    -   Price vs. Quantity Correlation (Heatmap)

## Project Structure

The core logic is encapsulated within the `RetailAnalyzer` class, which utilizes industry-standard libraries for data science:
-   **Pandas**: For data manipulation and structured analysis.
-   **NumPy**: For efficient numerical computations.
-   **Matplotlib**: For basic plotting and chart generation.
-   **Seaborn**: For advanced statistical visualizations.

## Requirements

Ensure you have Python installed along with the following libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

## Usage

1.  **Prepare your Data**: Ensure your dataset is in `.csv` format and contains the following columns:
    -   `Date`
    -   `Product`
    -   `Category`
    -   `Price`
    -   `Quantity Sold`
    -   `Total Sales`

2.  **Run the Script**:
    ```bash
    python retail_analyzer.py
    ```

3.  **Navigate the Menu**: Follow the on-screen prompts to load your file and choose between summary reports, filtering, or visualizations.

## Code Overview

-   `load_data(file_path)`: Validates file format, checks for required columns, converts data types, and fills missing values using medians.
-   `calculate_metrics()`: Uses NumPy arrays to process sales data and identify trends.
-   `filter_data(condition)`: Provides a dynamic interface for subsetting data based on user input.
-   `visualize_data()`: Uses Matplotlib and Seaborn to render graphical representations of the dataset.

## License

This project is made for learning based.
