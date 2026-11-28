# 期末倒计时 · 每日计划本
# 运行：py main.py
# ============================================================

import json
import os
import sys
import tkinter as tk
from datetime import date
from tkinter import messagebox

# ---------- 0. 定位“程序所在文件夹” ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if getattr(sys, "frozen", False):
    # 打包成 exe 后，__file__ 指向临时解压目录；
    # sys.executable 才是 exe 自己的路径。
    BASE_DIR = os.path.dirname(sys.executable)

# ---------- 1. 主窗口 ----------
root = tk.Tk()
root.title("期末倒计时 · 每日计划本")


def center_window(width, height):
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    x = (screen_w - width) // 2
    y = (screen_h - height) // 2
    root.geometry(f"{width}x{height}+{x}+{y}")


center_window(520, 600)
root.resizable(False, False)

title_label = tk.Label(root, text="期末倒计时 · 每日计划本",
                       font=("微软雅黑", 18, "bold"))
title_label.pack(pady=24)

# ---------- 2. 读取考试日期 ----------
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")
DATA_FILE = os.path.join(BASE_DIR, "plans.json")
DEFAULT_EXAM_DATE = date(2027, 1, 10)


def load_config():
    if not os.path.exists(CONFIG_FILE):
        return {}
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


config = load_config()
saved = config.get("exam_date", "")
EXAM_DATE = DEFAULT_EXAM_DATE
if saved:
    try:
        EXAM_DATE = date.fromisoformat(saved)
    except ValueError:
        EXAM_DATE = DEFAULT_EXAM_DATE

# ---------- 3. 倒计时 ----------
countdown_label = tk.Label(root, text="", font=("微软雅黑", 15, "bold"), fg="#1f2937")
countdown_label.pack(pady=(0, 15))


def refresh_countdown():
    left = (EXAM_DATE - date.today()).days
    if left > 0:
        text = f"距离 {EXAM_DATE.year}年{EXAM_DATE.month}月{EXAM_DATE.day}日 期末考试还有 {left} 天"
    elif left == 0:
        text = "今天就是考试日，加油！"
    else:
        text = "考试已经结束，辛苦了"
    countdown_label.config(text=text)
    if 0 <= left <= 7:
        countdown_label.config(fg="#dc2626")
    else:
        countdown_label.config(fg="#1f2937")

# ---------- 4. 修改考试日期 ----------
date_frame = tk.Frame(root)
date_frame.pack(pady=(0, 6))

date_label = tk.Label(date_frame, text="考试日期：", font=("微软雅黑", 10))
date_label.pack(side=tk.LEFT)

date_entry = tk.Entry(date_frame, width=12, font=("微软雅黑", 10))
date_entry.pack(side=tk.LEFT, padx=5)
date_entry.insert(0, EXAM_DATE.isoformat())


def save_exam_date():
    global EXAM_DATE
    text = date_entry.get().strip()
    try:
        new_date = date.fromisoformat(text)
    except ValueError:
        messagebox.showerror("日期格式不对", "请按 2027-01-10 的格式填写，例如 2027-01-10。")
        return
    EXAM_DATE = new_date
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump({"exam_date": EXAM_DATE.isoformat()}, f, ensure_ascii=False, indent=2)
    refresh_countdown()
    print("考试日期已保存：", EXAM_DATE)


date_button = tk.Button(
    date_frame,
    text="保存日期",
    font=("微软雅黑", 9),
    bg="#e5e7eb",
    fg="#1f2937",
    activebackground="#d1d5db",
    relief="flat",
    bd=0,
    padx=8,
    pady=2,
    cursor="hand2",
    command=save_exam_date,
)
date_button.pack(side=tk.LEFT)

# ---------- 5. 计划输入 ----------
input_label = tk.Label(root, text="今天要做什么？", font=("微软雅黑", 11))
input_label.pack(pady=10)

plan_entry = tk.Entry(root, width=36, font=("微软雅黑", 12))
plan_entry.pack(pady=5)

# ---------- 6. 计划数据 ----------
def load_plans():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_plans(plans):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(plans, f, ensure_ascii=False, indent=2)


plans = load_plans()


def add_plan():
    content = plan_entry.get().strip()
    if content == "":
        print("输入是空的，没有保存")
        return
    plans.append(content)
    save_plans(plans)
    refresh_list()
    plan_entry.delete(0, tk.END)
    print("已保存：", content, "（共", len(plans), "条）")


add_button = tk.Button(
    root,
    text="添加计划",
    font=("微软雅黑", 10, "bold"),
    bg="#3b82f6",
    fg="white",
    activebackground="#2563eb",
    activeforeground="white",
    relief="flat",
    bd=0,
    padx=18,
    pady=6,
    cursor="hand2",
    command=add_plan,
)
add_button.pack(pady=10)

# ---------- 7. 计划列表 ----------
plan_list = tk.Listbox(
    root,
    height=8,
    width=40,
    font=("微软雅黑", 11),
    bg="white",
    fg="#1f2937",
    relief="flat",
    highlightthickness=1,
    highlightbackground="#d1d5db",
    highlightcolor="#93c5fd",
    selectbackground="#dbeafe",
    selectforeground="#1f2937",
    activestyle="none",
    exportselection=False,
)
plan_list.pack(pady=10)


def refresh_list():
    plan_list.delete(0, tk.END)
    for p in plans:
        plan_list.insert(tk.END, p)
    plan_list.see(tk.END)


def delete_plan():
    selection = plan_list.curselection()
    if not selection:
        print("先在列表里点选一条，再点删除")
        return
    index = selection[0]
    removed = plans.pop(index)
    save_plans(plans)
    refresh_list()
    print("已删除：", removed, "（还剩", len(plans), "条）")


delete_button = tk.Button(
    root,
    text="删除选中",
    font=("微软雅黑", 10),
    bg="#e5e7eb",
    fg="#b91c1c",
    activebackground="#d1d5db",
    activeforeground="#7f1d1d",
    relief="flat",
    bd=0,
    padx=14,
    pady=4,
    cursor="hand2",
    command=delete_plan,
)
delete_button.pack(pady=6)

refresh_list()
refresh_countdown()

root.mainloop()
