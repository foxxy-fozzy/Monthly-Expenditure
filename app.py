import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

# ============================================================
# CẤU HÌNH TRANG
# ============================================================

st.set_page_config(
    page_title="Quản lý tài chính cá nhân",
    page_icon="💰",
    layout="wide"
)

# ============================================================
# CSS
# ============================================================

st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

.title {
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 5px;
}

.subtitle {
    color: #64748b;
    font-size: 17px;
    margin-bottom: 30px;
}

.card {
    background-color: white;
    padding: 20px;
    border-radius: 18px;
    border: 1px solid #e5e7eb;
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# TIÊU ĐỀ
# ============================================================

st.markdown(
    '<div class="title">💰 Quản lý tài chính cá nhân</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Theo dõi thu nhập, phân bổ ngân sách và kiểm soát chi tiêu hàng ngày'
    '</div>',
    unsafe_allow_html=True
)

# ============================================================
# KHỞI TẠO DỮ LIỆU
# ============================================================

categories = [
    "🍜 Ăn uống",
    "💡 Điện",
    "🏠 Tiền nhà",
    "💰 Tiền tiết kiệm",
    "📦 Khác"
]

if "expenses" not in st.session_state:
    st.session_state.expenses = pd.DataFrame(
        columns=["Ngày", "Danh mục", "Số tiền", "Ghi chú"]
    )

# ============================================================
# THU NHẬP
# ============================================================

st.header("💵 1. Thu nhập hàng tháng")

income = st.number_input(
    "Thu nhập mỗi tháng (VND)",
    min_value=0,
    value=10000000,
    step=500000
)

# ============================================================
# PHÂN BỔ NGÂN SÁCH
# ============================================================

st.header("📊 2. Phân bổ thu nhập")

col1, col2 = st.columns(2)

with col1:

    food = st.number_input(
        "🍜 Ăn uống",
        min_value=0,
        value=2500000,
        step=100000
    )

    electricity = st.number_input(
        "💡 Điện",
        min_value=0,
        value=500000,
        step=100000
    )

    rent = st.number_input(
        "🏠 Tiền nhà",
        min_value=0,
        value=3000000,
        step=100000
    )

with col2:

    saving = st.number_input(
        "💰 Tiền tiết kiệm",
        min_value=0,
        value=3000000,
        step=100000
    )

    other = st.number_input(
        "📦 Khác",
        min_value=0,
        value=1000000,
        step=100000
    )

budgets = {
    "🍜 Ăn uống": food,
    "💡 Điện": electricity,
    "🏠 Tiền nhà": rent,
    "💰 Tiền tiết kiệm": saving,
    "📦 Khác": other
}

total_budget = sum(budgets.values())
unallocated = income - total_budget

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💵 Thu nhập",
        f"{income:,.0f} VND"
    )

with col2:
    st.metric(
        "📊 Tổng ngân sách",
        f"{total_budget:,.0f} VND"
    )

with col3:
    st.metric(
        "💸 Chưa phân bổ",
        f"{unallocated:,.0f} VND"
    )

if total_budget > income:
    st.error(
        f"🚨 Ngân sách vượt thu nhập "
        f"{total_budget - income:,.0f} VND!"
    )

elif unallocated > 0:
    st.info(
        f"💡 Bạn còn {unallocated:,.0f} VND chưa phân bổ."
    )

else:
    st.success("✅ Bạn đã phân bổ toàn bộ thu nhập.")

# ============================================================
# NHẬP CHI TIÊU HÀNG NGÀY
# ============================================================

st.header("📅 3. Nhập chi tiêu hàng ngày")

with st.form("expense_form"):

    expense_date = st.date_input(
        "Ngày chi tiêu",
        value=date.today()
    )

    category = st.selectbox(
        "Danh mục",
        categories
    )

    amount = st.number_input(
        "Số tiền (VND)",
        min_value=0,
        value=0,
        step=10000
    )

    note = st.text_input(
        "Ghi chú",
        placeholder="Ví dụ: ăn trưa, mua sách..."
    )

    add_expense = st.form_submit_button(
        "➕ Thêm khoản chi",
        use_container_width=True
    )

if add_expense:

    if amount <= 0:

        st.error("❌ Vui lòng nhập số tiền hợp lệ.")

    else:

        new_row = pd.DataFrame({
            "Ngày": [expense_date],
            "Danh mục": [category],
            "Số tiền": [amount],
            "Ghi chú": [note]
        })

        st.session_state.expenses = pd.concat(
            [st.session_state.expenses, new_row],
            ignore_index=True
        )

        st.success("✅ Đã thêm khoản chi!")

# ============================================================
# PHÂN TÍCH CHI TIÊU
# ============================================================

expenses = st.session_state.expenses

if len(expenses) > 0:

    st.header("📈 4. Tình hình tài chính")

    total_spent = expenses["Số tiền"].sum()
    cash_remaining = income - total_spent

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "💸 Đã chi",
            f"{total_spent:,.0f} VND"
        )

    with col2:
        st.metric(
            "💰 Còn lại",
            f"{cash_remaining:,.0f} VND"
        )

    with col3:

        spending_percentage = (
            total_spent / income * 100
            if income > 0 else 0
        )

        st.metric(
            "📊 Đã sử dụng",
            f"{spending_percentage:.1f}%"
        )

    # ========================================================
    # THEO DÕI TỪNG DANH MỤC
    # ========================================================

    st.subheader("🔍 Theo dõi ngân sách từng danh mục")

    category_spending = (
        expenses
        .groupby("Danh mục")["Số tiền"]
        .sum()
    )

    for category in categories:

        budget = budgets[category]

        spent = category_spending.get(
            category,
            0
        )

        if budget > 0:
            percentage = spent / budget
        else:
            percentage = 0

        st.write(
            f"**{category}**: "
            f"{spent:,.0f} / {budget:,.0f} VND"
        )

        st.progress(
            min(percentage, 1.0)
        )

        if spent > budget:

            st.error(
                f"🚨 {category}: "
                f"Bạn đã vượt ngân sách "
                f"{spent - budget:,.0f} VND!"
            )

        elif percentage >= 0.8:

            st.warning(
                f"⚠️ {category}: "
                f"Bạn đã sử dụng {percentage * 100:.1f}% ngân sách."
            )

        else:

            remaining = budget - spent

            st.success(
                f"✅ Còn lại {remaining:,.0f} VND."
            )

    # ========================================================
    # BIỂU ĐỒ
    # ========================================================

    st.header("📊 5. Biểu đồ chi tiêu")

    chart_data = pd.Series({
        category: category_spending.get(category, 0)
        for category in categories
    })

    col1, col2 = st.columns(2)

    with col1:

        fig, ax = plt.subplots(
            figsize=(7, 5)
        )

        ax.bar(
            chart_data.index,
            chart_data.values
        )

        ax.set_title(
            "Chi tiêu theo danh mục"
        )

        ax.set_ylabel(
            "VND"
        )

        plt.xticks(
            rotation=30,
            ha="right"
        )

        st.pyplot(fig)

        plt.close(fig)

    with col2:

        fig2, ax2 = plt.subplots(
            figsize=(7, 5)
        )

        ax2.pie(
            chart_data.values,
            labels=chart_data.index,
            autopct="%1.1f%%"
        )

        ax2.set_title(
            "Tỷ trọng chi tiêu"
        )

        st.pyplot(fig2)

        plt.close(fig2)

    # ========================================================
    # LỊCH SỬ
    # ========================================================

    st.header("🧾 6. Lịch sử chi tiêu")

    display_data = expenses.copy()

    display_data["Số tiền"] = display_data[
        "Số tiền"
    ].apply(
        lambda x: f"{x:,.0f} VND"
    )

    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True
    )

    # ========================================================
    # XÓA DỮ LIỆU
    # ========================================================

    if st.button("🗑️ Xóa toàn bộ lịch sử"):

        st.session_state.expenses = pd.DataFrame(
            columns=[
                "Ngày",
                "Danh mục",
                "Số tiền",
                "Ghi chú"
            ]
        )

        st.rerun()

else:

    st.info(
        "📭 Chưa có dữ liệu chi tiêu. "
        "Hãy nhập khoản chi đầu tiên."
    )

# ============================================================
# LỜI NHẮC
# ============================================================

st.markdown("---")

st.info(
    "💡 **Gợi ý:** Nếu một danh mục thường xuyên vượt ngân sách, "
    "hãy xem lại các khoản chi nhỏ hàng ngày. Những khoản nhỏ "
    "cộng lại có thể tạo ra sự khác biệt lớn vào cuối tháng."
)

st.caption(
    "Ứng dụng phục vụ mục đích theo dõi và lập ngân sách cá nhân, "
    "không phải tư vấn tài chính."
)
