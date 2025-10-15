import tkinter as tk # GUI用にインポート
from screen import input_screen, total_m_screen, total_y_screen # 各スクリーン表示をインポート

# メイン画面を作成
def main():
    root = tk.Tk()
    root.geometry("300x200")
    root.title("家計簿入力プログラム")

    # 家計簿入力開始ボタン
    btn_s = tk.Button(text="家計簿への入力を開始する!", command=input_screen, width=27)
    btn_s.pack(pady=(70, 25))

    # 横並び用フレーム
    frame = tk.Frame(root)
    frame.pack(pady=(0, 10))

    # 今月データボタン
    btn_m = tk.Button(frame, text="今月データ", command=total_m_screen, width=12)
    btn_m.pack(side="left", padx=5)

    # 年間データボタン
    btn_y = tk.Button(frame, text="年間データ", command=total_y_screen, width=12)
    btn_y.pack(side="left", padx=5)

    root.mainloop()

if __name__ == "__main__":
    main()
    