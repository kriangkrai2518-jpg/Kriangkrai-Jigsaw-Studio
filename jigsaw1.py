import streamlit as st

# --- ส่วนที่ 1: Module Database ---
modules = {
    "RSI Filter": {
        "code": "\n// [Module: RSI]\nrsi_val = ta.rsi(close, 14)\nrsi_is_os = rsi_val <= 30\nrsi_is_ob = rsi_val >= 70\n",
        "logic_buy": "rsi_is_os",
        "logic_sell": "rsi_is_ob"
    },
    "SR Core": {
        "code": "\n// [Module: SR]\nsr_hi = ta.highest(high, 20)\nsr_lo = ta.lowest(low, 20)\nsr_hit_bot = low <= sr_lo[1]\nsr_hit_top = high >= sr_hi[1]\n",
        "logic_buy": "sr_hit_bot",
        "logic_sell": "sr_hit_top"
    },
    "EMA Cross": {
        "code": "\n// [Module: EMA Cross]\nema_fast = ta.ema(close, 9)\nema_slow = ta.ema(close, 21)\nema_bull = ta.crossover(ema_fast, ema_slow)\nema_bear = ta.crossunder(ema_fast, ema_slow)\n",
        "logic_buy": "ema_bull",
        "logic_sell": "ema_bear"
    }
}

# --- ส่วนที่ 2: UI ---
st.set_page_config(page_title="Kriangkrai Jigsaw Studio", layout="wide")
st.title("🧩 Kriangkrai Jigsaw Code Generator")

col1, col2 = st.columns([1, 2])

with col1:
    st.header("1. เลือกจิกซอว์")
    selected_mods = st.multiselect("เลือกโมดูลที่ต้องการ:", list(modules.keys()))

    st.divider()
    st.header("2. การบันทึกหน้าจอ")
    st.info("แนะนำให้ใช้ OBS Studio เพื่อคุณภาพสูงสุด")

with col2:
    st.header("3. ผลลัพธ์ Pine Script")

    final_code = "//@version=5\nindicator('My Jigsaw Strategy', overlay=true, max_labels_count=500)\n"

    logic_buys = []
    logic_sells = []

    if selected_mods:
        for mod in selected_mods:
            final_code += modules[mod]["code"]
            logic_buys.append(modules[mod]["logic_buy"])
            logic_sells.append(modules[mod]["logic_sell"])

        # เชื่อม Logic
        buy_str = " and ".join(logic_buys)
        sell_str = " and ".join(logic_sells)

        final_code += f"\n// --- Logic Assembly ---\nbuy_condition = {buy_str}\nsell_condition = {sell_str}\n"

        # ส่วนที่ 4: Visual (เปลี่ยนจาก Arrow เป็น Circle)
        final_code += "\n// --- Visual (Display as Dots) ---\n"
        final_code += "plotshape(buy_condition, title='Buy Dot', style=shape.circle, location=location.belowbar, color=color.new(color.lime, 0), size=size.tiny)\n"
        final_code += "plotshape(sell_condition, title='Sell Dot', style=shape.circle, location=location.abovebar, color=color.new(color.red, 0), size=size.tiny)"
    else:
        final_code += "\n// กรุณาเลือกโมดูลที่ด้านซ้าย..."

    st.code(final_code, language="pinescript")
    st.download_button("💾 Download Pine Script", final_code, file_name="kriangkrai_jigsaw.txt")
from PyInstaller.utils.hooks import copy_metadata
datas = copy_metadata('streamlit')