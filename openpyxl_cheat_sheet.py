"""
OpenPyXL (Reading, Writing & Styling Excel `.xlsx` Files) - Comprehensive Cheat Sheet
Organized by Workflow: Setup & Version Check, Creating/Loading Workbooks & Sheets,
Reading & Writing Cells/Rows/Columns, Formulas & Number Formatting, Styling (Fonts,
Fills, Borders, Alignment), Column Widths / Freeze Panes / AutoFilter, Tables &
Conditional Formatting, Data Validation (Dropdowns), Charts, and Pandas Integration.

Each section includes its own `import` / `from ... import ...` statements directly
inside so you can copy-paste any block into your project independently.

Note: Blocks that read/write files are commented out so the file passes syntax
checks cleanly and stays safe to keep alongside your projects.
"""

# =============================================================================
# 1. INSTALLATION & VERSION CHECK
# =============================================================================
# Install: pip install -U openpyxl pandas
# import openpyxl
# print("OpenPyXL version:", openpyxl.__version__)


# =============================================================================
# 2. CREATING, LOADING & MANAGING WORKBOOKS / SHEETS
# =============================================================================
# from openpyxl import Workbook, load_workbook

# Create a new workbook
# wb = Workbook()
# ws = wb.active                       # Get default active sheet
# ws.title = "Summary"                 # Rename sheet

# Add, reorder, copy, or remove sheets
# ws_data = wb.create_sheet(title="Data", index=1)
# ws_copy = wb.copy_worksheet(ws_data)
# wb.remove(ws_copy)
# print("Sheet names:", wb.sheetnames)

# Load an existing workbook
# data_only=True reads cached formula VALUES instead of formula strings
# wb_existing = load_workbook("report.xlsx", data_only=False)
# ws_existing = wb_existing["Data"]

# Save workbook to disk
# wb.save("output.xlsx")


# =============================================================================
# 3. READING & WRITING CELLS, ROWS & COLUMNS
# =============================================================================
# from openpyxl import Workbook

# wb = Workbook()
# ws = wb.active

# Write single cells (A1 notation or 1-indexed row/column)
# ws["A1"] = "Asset"
# ws["B1"] = "Temp_C"
# ws.cell(row=1, column=3, value="Vibration")

# Append full rows cleanly (great for loops / streaming data)
# rows = [
#     ["Pump P-101", 72.4, 2.8],
#     ["Pump P-102", 88.1, 4.9],
#     ["Fan M-201",  65.0, 1.9],
# ]
# for r in rows:
#     ws.append(r)

# Read cell values (values_only=True returns raw Python values instead of Cell objects)
# for row in ws.iter_rows(min_row=2, max_col=3, values_only=True):
#     asset, temp, vib = row
#     print(asset, temp, vib)

# Dimensions of populated area
# print("Rows:", ws.max_row, "| Cols:", ws.max_column)


# =============================================================================
# 4. EXCEL FORMULAS & NUMBER FORMATTING
# =============================================================================
# Always write Excel formula names in UPPERCASE English with commas
# ws["B5"] = "=AVERAGE(B2:B4)"
# ws["C5"] = "=MAX(C2:C4)"
# ws["D2"] = '=IF(B2>85,"ALERT","OK")'

# Common number formats (cell.number_format)
# ws["B2"].number_format = "0.0"             # One decimal place
# ws["B2"].number_format = "#,##0.00"        # Thousands separator + 2 decimals
# ws["E2"].number_format = "0.0%"            # Percentage
# ws["F2"].number_format = "$#,##0.00"       # Currency
# ws["G2"].number_format = "yyyy-mm-dd"      # ISO Date


# =============================================================================
# 5. STYLING (Fonts, Fills, Borders, Alignment)
# =============================================================================
# from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

# header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
# header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
# center_align = Alignment(horizontal="center", vertical="center", wrap_text=True)

# thin_side = Side(style="thin", color="BFBFBF")
# cell_border = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

# Apply styling to header row (row 1)
# for cell in ws[1]:
#     cell.font = header_font
#     cell.fill = header_fill
#     cell.alignment = center_align
#     cell.border = cell_border


# =============================================================================
# 6. LAYOUT: COLUMN WIDTHS, ROW HEIGHTS, FREEZE PANES & AUTOFILTER
# =============================================================================
# from openpyxl.utils import get_column_letter

# Auto-fit column widths based on longest value (+ padding)
# for col_idx in range(1, ws.max_column + 1):
#     col_letter = get_column_letter(col_idx)
#     max_len = max(len(str(ws.cell(row=r, column=col_idx).value or "")) for r in range(1, ws.max_row + 1))
#     ws.column_dimensions[col_letter].width = max(12, max_len + 3)

# Set header row height
# ws.row_dimensions[1].height = 24

# Merge cells (e.g., for a report title banner)
# ws.merge_cells("A1:D1")

# Freeze header row so it stays visible while scrolling
# ws.freeze_panes = "A2"

# Enable AutoFilter dropdowns on the header range
# ws.auto_filter.ref = f"A1:{get_column_letter(ws.max_column)}{ws.max_row}"


# =============================================================================
# 7. CONDITIONAL FORMATTING & DATA VALIDATION (Dropdowns)
# =============================================================================
# from openpyxl.styles import PatternFill
# from openpyxl.formatting.rule import CellIsRule
# from openpyxl.worksheet.datavalidation import DataValidation

# Highlight temperatures > 85 in light red fill
# red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
# ws.conditional_formatting.add(
#     "B2:B100",
#     CellIsRule(operator="greaterThan", formula=["85"], fill=red_fill),
# )

# Add dropdown list validation to a column
# dv = DataValidation(type="list", formula1='"OK,WARN,ALERT"', allow_blank=True)
# ws.add_data_validation(dv)
# dv.add("D2:D100")


# =============================================================================
# 8. CHARTS (BarChart / LineChart Embedded Directly in Sheet)
# =============================================================================
# from openpyxl.chart import BarChart, Reference

# chart = BarChart()
# chart.type = "col"                   # "col" = vertical bars, "bar" = horizontal bars
# chart.title = "Temperature by Asset (°C)"
# chart.y_axis.title = "°C"

# data_ref = Reference(ws, min_col=2, min_row=1, max_row=4)    # Includes header
# cats_ref = Reference(ws, min_col=1, min_row=2, max_row=4)    # Category labels
# chart.add_data(data_ref, titles_from_data=True)
# chart.set_categories(cats_ref)
# ws.add_chart(chart, "F2")            # Anchor top-left corner at cell F2


# =============================================================================
# 9. PANDAS INTEGRATION (`dataframe_to_rows` & `ExcelWriter`)
# =============================================================================
# import pandas as pd
# from openpyxl import Workbook
# from openpyxl.utils.dataframe import dataframe_to_rows

# Write a DataFrame into an OpenPyXL worksheet (so you can style it afterward)
# wb = Workbook()
# ws = wb.active
# for row in dataframe_to_rows(df, index=False, header=True):
#     ws.append(row)
# wb.save("styled_from_pandas.xlsx")

# Or append/write multiple sheets via pandas ExcelWriter
# with pd.ExcelWriter("multi_sheet.xlsx", engine="openpyxl") as writer:
#     df_summary.to_excel(writer, sheet_name="Summary", index=False)
#     df_raw.to_excel(writer, sheet_name="RawData", index=False)


if __name__ == "__main__":
    print("OpenPyXL cheat sheet loaded cleanly (syntax OK)!")
