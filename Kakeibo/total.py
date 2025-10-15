import os # ファイル操作用
from datetime import date # 日付を取得
import xlwings as xw # Excel操作
from dateutil.relativedelta import relativedelta #日時計算 

# 検索フォルダの設定
m_data_dir = "data"
y_data_dir = "data/sample" # 年間データはsampleから

# 今月ファイル名を取得
this_month = date.today().strftime("%m")
this_year = date.today().strftime("%y")

# 今月データの取得
def get_month_data():
    filepath = os.path.join(m_data_dir, f"{this_year}{this_month}.xlsx")
    if not os.path.isfile(filepath):
        print("対象ファイルがありません")
        return 0, 0, 0, 0
    
    # アプリ起動、Sheet1取得
    app  = xw.App(visible=False) # バックグラウンド起動
    book = app.books.open(filepath)
    sheet = book.sheets["Sheet1"]

    # 値を取得、値が無い場合は０とする
    food = sheet.range("B35").value or 0
    daily =sheet.range("E35").value or 0
    entertaiment = sheet.range("H35").value or 0
    event = sheet.range("K35").value or 0
    
    # ファイルを閉じる
    book.close()

    return food, daily, entertaiment, event


# 年間データの取得
def get_year_data():
    today = date.today()
    total_food = 0
    total_daily = 0
    total_entertainment = 0
    total_event = 0
    count = 0

    app = xw.App(visible=False)
    try:
        for i in range(12): # 「ファイルを探す→合計する」を12回(1年分)繰り返す
            target_date = today - relativedelta(months=i) #ファイル名を「yymm.xlsx」形式に
            filename = target_date.strftime("%y%m") + ".xlsx"
            filepath = os.path.join(y_data_dir, filename)

            if os.path.isfile(filepath): # ファイルを対象フォルダ内から探す
                book = app.books.open(filepath)
                sheet = book.sheets["Sheet1"]

                # ファイルがあった場合は値を取得、値が無い場合は０とする
                food = sheet.range("B35").value or 0 
                daily = sheet.range("E35").value or 0
                entertainment = sheet.range("H35").value or 0
                event = sheet.range("K35").value or 0

                # 合計していく
                total_food += food
                total_daily += daily
                total_entertainment += entertainment
                total_event += event

                # 合計したファイルの数を加算
                count += 1

                # ファイルを閉じる
                book.close()

            else: # ファイルが無い場合はスキップ
                continue
        
        if count == 0: # ファイルが無い場合は”対象ファイルがありません。”と出力
            print("対象ファイルがありません。")
            return 0, 0, 0, 0

        # 平均値を計算して返す
        avg_food = total_food / count
        avg_daily = total_daily / count
        avg_entertainment = total_entertainment / count
        avg_event = total_event / count

        return avg_food, avg_daily, avg_entertainment, avg_event

    finally:
        app.quit()
