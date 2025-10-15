import os # ファイル操作用
import openpyxl as ex # Excel操作
from datetime import date # 日付を取得
from tkinter import messagebox # GUIのダイアログ表示
from utils import get_input_values # get_input_values関数をインポート

# 保存先フォルダの設定
data_dir = "data"
os.makedirs(data_dir, exist_ok=True)

# 今月ファイル名取得用
this_month = date.today().strftime("%m")
this_year = date.today().strftime("%y")

# Excel存在確認＆新規作成
def find_excel(excel_name):
    filepath = os.path.join(data_dir, f"{excel_name}.xlsx")
    if not os.path.isfile(filepath):
        wb = ex.load_workbook("template.xlsx")
        ws = wb["Sheet1"]
        ws["A1"].value = f"{this_year}年{this_month}月  家計簿"
        wb.save(filepath)

# 対象Excel内で空の行番号およびデータナンバーを制定
def find_empty_row(filepath):
    wb = ex.load_workbook(filepath)
    ws = wb["Sheet1"]
    row = 6
    idx = 1
    while ws[f"A{row}"].value not in (None, ""):
        row += 1
        idx += 1
    wb.close()
    return row, idx

# Excelへデータを転記
def input_excel(filepath):
    input_date, category, expense, memo = get_input_values()
    row, idx = find_empty_row(filepath)
    wb = ex.load_workbook(filepath)
    ws = wb["Sheet1"]
    ws.cell(row=row, column=1, value=idx)
    ws.cell(row=row, column=2, value=input_date)
    ws.cell(row=row, column=4, value=category)
    ws.cell(row=row, column=7, value=expense)
    ws.cell(row=row, column=10, value=memo)
    wb.save(filepath)

# Excel上書き保存
def save_excel():
    filename = f"{this_year}{this_month}"
    filepath = os.path.join(data_dir,  f"{filename}.xlsx")
    find_excel(filename)
    input_excel(filepath)
    messagebox.showinfo("保存完了", "Excelへの保存が完了しました。")