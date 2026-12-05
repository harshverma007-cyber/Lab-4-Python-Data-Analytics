# Lab 4 – Python Data Analytics

This repository contains the six Lab 4 programming questions. Each question has its own folder with a Python program and three sample runs.

## Requirements

Install the libraries before running the programs:

```bash
python -m pip install numpy pandas matplotlib seaborn
```

Run a program from its question folder, for example:

```bash
python numpy_array_analyzer.py
```

Enter the input when the program asks for it. Programs that create CSV files or charts save them in the same folder as the Python file.

## Questions

| Folder | Topic | Main file |
|---|---|---|
| `Q1_NumPy_Array_Analyzer` | NumPy arrays, slicing and vectorized addition | `numpy_array_analyzer.py` |
| `Q2_Pandas_Filtering_Sorting` | Filtering and sorting student records | `pandas_filtering.py` |
| `Q3_Missing_Value_Cleaning` | Filling missing values and category averages | `missing_value_cleaning.py` |
| `Q4_Sales_Visualization` | Matplotlib line chart and Seaborn bar chart | `sales_visualization.py` |
| `Q5_Student_Performance` | Student averages and pass/fail analysis | `student_performance.py` |
| `Q6_Sales_Category_Report` | Product revenue and category report | `sales_category_report.py` |

## Sample files and generated files

Each question folder contains three `.txt` sample runs. The sample run files show the input followed by the expected console output.

The submitted generated files were created using **Sample 1** in the relevant folder:

- Q3: `cleaned_data.csv`
- Q4: `sales_line.png` and `sales_bar.png`
- Q5: `student_report.csv`
- Q6: `category_report.csv` and `category_sales.png`

## Notes

The programs use straightforward Python, Pandas and NumPy operations. Input order is kept wherever the question asks for it. Displayed averages and revenue values use two decimal places.
