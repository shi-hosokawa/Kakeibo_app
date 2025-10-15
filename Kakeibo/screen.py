import tkinter as tk # GUI用にインポート
from tkinter import ttk # Comboboxなどに使用
from datetime import datetime # 日付を取得
from excel_io import save_excel # save_excel関数をインポート
import utils # utils.pyを丸ごとインポート
from total import get_month_data, get_year_data # データ取得の関数をインポート
from matplotlib.figure import Figure # グラフ描画クラス
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg # グラフ表示バックエンド
from matplotlib import rcParams # matplotlib の設定オプション

##### 入力画面を表示 #####
def input_screen():
    sub = tk.Toplevel()
    sub.geometry("800x200")
    sub.title("入力画面")

    # Frameを作成してsub に配置（中央寄せの親コンテナ）
    frame = tk.Frame(sub)
    frame.grid(padx=20, pady=20, sticky="nsew")

    # sub の行・列の重みを設定し中央にframeを拡げて配置
    sub.grid_rowconfigure(0, weight=1)
    sub.grid_columnconfigure(0, weight=1)

    # 重み付け
    for i in range(4):
        frame.grid_columnconfigure(i, weight=1)

    # 入力初期値、プルダウンメニュー
    today = datetime.now().strftime("%Y/%m/%d")
    categories = ["食費", "日用品", "交際費", "イベント"]
    expense_var = tk.StringVar()
    
    # 数値入力時のカンマ表示
    def format_expense(*args):
        value = expense_var.get().replace(",", "")
        if value.isdigit():
            formatted = "{:,}".format(int(value))
            expense_var.set(formatted)
        elif value == "":
            pass  # 空入力は許容
        else:
            expense_var.set("".join(filter(str.isdigit, value)))  # 数字以外を排除

    #　必須項目が入力がされているかの確認
    def validate_inputs(*args):
        if (entry_input_date.get().strip() != "" and
            entry_categories.get().strip() != "" and
            expense_var.get().replace(",", "").strip().isdigit()):
            btn_save.config(state="normal")
        else:
            btn_save.config(state="disabled")

    # 各入力項目（入力日）
    entry_input_date = ttk.Combobox(frame)
    entry_input_date.set(today)
    entry_input_date.grid(row=1, column=0)
    ttk.Label(frame, text="入力日").grid(row=0, column=0)
    utils.entry_input_date = entry_input_date

     # 各入力項目（費用項目）
    entry_categories = ttk.Combobox(frame, values=categories)
    entry_categories.grid(row=1, column=1)
    ttk.Label(frame, text="費用項目").grid(row=0, column=1)
    utils.entry_categories = entry_categories
    
    # 各入力項目（金額）
    entry_expense = tk.Entry(frame, textvariable=expense_var)
    entry_expense.grid(row=1, column=2)
    ttk.Label(frame, text="金 額").grid(row=0, column=2)
    utils.entry_expense = entry_expense

    # 各入力項目（メモ）
    entry_memo = tk.Entry(frame)
    entry_memo.grid(row=1, column=3)
    ttk.Label(frame, text="メ モ").grid(row=0, column=3)
    utils.entry_memo = entry_memo

    # Entry（EntryとCombobox）の文字寄せ（中央揃え）
    entry_input_date.configure(justify="center")
    entry_categories.configure(justify="center")
    entry_expense.configure(justify="right")
    entry_memo.configure(justify="left")

    # 入力監視
    entry_input_date.bind("<<ComboboxSelected>>", validate_inputs)
    entry_categories.bind("<<ComboboxSelected>>", validate_inputs)
    expense_var.trace("w", format_expense)
    expense_var.trace_add("write", validate_inputs)

    # ボタン配置
    btn_frame = tk.Frame(frame)
    btn_frame.grid(row=2, column=0, columnspan=4, pady=20)
    
    # 入力値のリセット
    def reset():
        entry_input_date.set(today)
        entry_categories.set("")
        expense_var.set("")
        entry_memo.delete(0, tk.END)

    # 入力のキャンセル、ウィンドウを閉じる
    def cancel():
        sub.destroy()

    # 各入力ボタン（リセット）
    btn_reset = tk.Button(btn_frame, text="リセット", command=reset, width=15)
    btn_reset.grid(row=0, column=0, padx=10)

    # 各入力ボタン（入力キャンセル）
    btn_cancel = tk.Button(btn_frame, text="入力キャンセル", command=cancel, width=15)
    btn_cancel.grid(row=0, column=1, padx=10)

    # 各入力ボタン（Excel保存）
    btn_save = tk.Button(btn_frame, text="Excelへ保存する!", command=lambda: [save_excel(), sub.destroy()], width=20, state="disabled")
    btn_save.grid(row=0, column=2, padx=10)

##### 今月画面を表示 ######
def total_m_screen():
    total_m = tk.Toplevel()
    total_m.geometry("1000x625")
    total_m.title("今月データ")

    def show_month_graph():
        food, daily, entertaiment, event = get_month_data() # 今月データの取得
 
        # グラフ用のデータ準備
        categories = ['食費', '日用品', '交際費', 'イベント']
        values = [food, daily, entertaiment, event]

        # matplotlibのフォント設定（日本語対応）
        rcParams['font.family'] = 'MS Gothic' 
        
        # Figure作成
        fig = Figure(figsize=(6,4), dpi=100)
        ax = fig.add_subplot(111)
        bars = ax.bar(categories, values, color=['#FF9999','#99FF99','#9999FF','#FFCC99'])
        ax.set_ylabel("金額 (円)")
        ax.set_title("今月の合計金額")
        ax.grid(axis='y', linestyle='--', alpha=0.7)

        # 各棒グラフの上に金額を表示
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2, # 棒の中央
                height,                            # 棒の高さの位置
                f'{value:,}円',                    # カンマ区切りの数値文字列
                ha='center',                       # 横中央揃え
                va='bottom',                       # 下端基準で棒の上に表示
                fontsize=10,
                fontweight='bold',
                color='black'        )

        # tkinterに描画
        canvas = FigureCanvasTkAgg(fig, master=total_m)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    show_month_graph()


##### 年間画面を表示 #####
def total_y_screen():
    total_y = tk.Toplevel()
    total_y.geometry("1000x625")
    total_y.title("年間データ")
     
    def show_month_graph():
        avg_food, avg_daily, avg_entertainment, avg_event = get_year_data() #年間データの取得

        # グラフ用のデータ準備
        categories = ['食費', '日用品', '交際費', 'イベント']
        values = [avg_food, avg_daily, avg_entertainment, avg_event]

        # matplotlibのフォント設定（日本語対応）
        rcParams['font.family'] = 'MS Gothic' 
        
        # Figure作成
        fig = Figure(figsize=(6,4), dpi=100)
        ax = fig.add_subplot(111)
        bars = ax.bar(categories, values, color=['#FF9999','#99FF99','#9999FF','#FFCC99'])
        ax.set_ylabel("金額 (円)")
        ax.set_title("年間の月平均金額")
        ax.grid(axis='y', linestyle='--', alpha=0.7)

        # 各棒グラフの上に金額を表示
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2, # 棒の中央
                height,                            # 棒の高さの位置
                f'{value:,}円',                    # カンマ区切りの数値文字列
                ha='center',                       # 横中央揃え
                va='bottom',                       # 下端基準で棒の上に表示
                fontsize=10,
                fontweight='bold',
                color='black'        )

        # tkinterに描画
        canvas = FigureCanvasTkAgg(fig, master=total_y)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    show_month_graph()

