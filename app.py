import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tạo dữ liệu
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],

    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 7, 8, 10],

    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 8, 7, 9],

    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 8, 8, 9, 10]
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. Tiêu đề website
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 5. Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# 6. Thống kê
diem_tb = df["Tong_ket"].mean()

sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]

so_sv_dat = (df["Tong_ket"] >= 5).sum()

st.subheader("Thống kê kết quả")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Số sinh viên đạt", so_sv_dat)
col3.metric("Điểm cao nhất", sv_cao["Ho_ten"])
col4.metric("Điểm thấp nhất", sv_thap["Ho_ten"])

# 7. Chọn sinh viên
st.subheader("Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", round(sv["Tong_ket"], 2))
st.write("Xếp loại:", sv["Xep_loai"])

# 8. Biểu đồ
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])

ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlim(0, 10)

st.pyplot(fig)

# 9. Thông tin người tạo
st.markdown("---")

st.caption("Người thực hiện: "Nguyễn Thị Trà Giang"")
st.caption("MSSV: 044308006211")