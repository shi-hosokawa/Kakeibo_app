# グローバル保持用（取得時に使用）
entry_input_date = None
entry_categories = None
entry_expense = None
entry_memo = None

# 入力値を取得
def get_input_values():
    date = entry_input_date.get()
    category = entry_categories.get()
    expense = int(entry_expense.get().replace(",", ""))
    memo = entry_memo.get()
    return date, category, expense, memo
