import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
st.set_page_config(
    page_title="Quản Lý Điểm Sinh Viên", page_icon="🎓", layout="wide"
)
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("---")
@st.cache_data
def load_data():
  data = {
      'Ho_ten': [
          'An',
          'Bình',
          'Chi',
          'Dũng',
          'Hà',
          'Lan',
          'Minh',
          'Nam',
          'Phúc',
          'Trang',
      ],
      'Chuyen_can': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.0, 10.0],
      'Giua_ky': [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.0, 9.0],
      'Cuoi_ky': [8.0, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
  }
  df = pd.DataFrame(data)
  df['Tong_ket'] = (
      df['Chuyen_can'] * 0.2 + df['Giua_ky'] * 0.3 + df['Cuoi_ky'] * 0.5
  ).round(2)
  def xep_loai(score):
    if score >= 8.5:
      return 'Giỏi'
    elif score >= 7.0:
      return 'Khá'
    elif score >= 5.0:
      return 'Trung bình'
    else:
      return 'Yếu'
  df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)
  return df
df = load_data()
st.subheader('Bảng điểm chi tiết 10 sinh viên')
st.dataframe(df, use_container_width=True)
st.write('---')
st.subheader('Thống kê chung của lớp')
dtb_lop = round(df['Tong_ket'].mean(), 2)
sv_max = df.loc[df['Tong_ket'].idxmax()]
sv_min = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5.0).sum()
col1, col2, col3, col4 = st.columns(4)
col1.metric('Điểm TB cả lớp', f'{dtb_lop}')
col2.metric('Điểm cao nhất', f"{sv_max['Ho_ten']}", f"{sv_max['Tong_ket']} điểm")
col3.metric(
    'Điểm thấp nhất', f"{sv_min['Ho_ten']}", f"{sv_min['Tong_ket']} điểm"
)
col4.metric('Số SV đạt (>=5.0)', f'{so_sv_dat}/{len(df)}')
st.write('---')
st.subheader('Tra cứu điểm sinh viên')
selected_sv = st.selectbox('Chọn tên sinh viên:', df['Ho_ten'].tolist())
if selected_sv:
  sv_info = df[df['Ho_ten'] == selected_sv].iloc
  c1, c2, c3, c4, c5 = st.columns(5)
  # Đã sửa: Đổi tên khóa truy cập về đúng tên cột trong DataFrame
  c1.metric('Chuyên cần', f"{sv_info['Chuyen_can']}")
  c2.metric('Giữa kỳ', f"{sv_info['Giua_ky']}")
  c3.metric('Cuối kỳ', f"{sv_info['Cuoi_ky']}")
  c4.metric('Điểm tổng kết', f"{sv_info['Tong_ket']}")
  c5.metric('Xếp loại', f"{sv_info['Xep_loai']}")
st.write('---')
st.subheader('Biểu đồ điểm tổng kết của 10 sinh viên')
fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(df['Ho_ten'], df['Tong_ket'], color='#4C92C3', edgecolor='black')
for bar in bars:
  yval = bar.get_height()
  ax.text(
      bar.get_x() + bar.get_width() / 2.0,
      yval + 0.1,
      f'{yval}',
      ha='center',
      va='bottom',
      fontsize=9,
  )
ax.set_title('Biểu đồ Điểm Tổng Kết', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Họ và Tên Sinh Viên', fontsize=11)
ax.set_ylabel('Điểm Tổng Kết', fontsize=11)
ax.set_ylim(0, 10.5)
ax.grid(axis='y', linestyle='--', alpha=0.7)
st.pyplot(fig)
st.write('---')
st.caption('Ứng dụng được tạo bởi: Nguyễn Thị Anh Thơ - MSSV: 082308007329')
