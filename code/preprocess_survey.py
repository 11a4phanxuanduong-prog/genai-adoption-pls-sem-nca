import pandas as pd
import numpy as np

def preprocess_survey_data(input_file, output_file='DuLieu_SmartPLS.csv'):
    # 1. Đọc dữ liệu khảo sát gốc
    df_raw = pd.read_csv(input_file)
    total_initial = len(df_raw)
    current_count = total_initial
    
    print("=" * 65)
    print(f" BẮT ĐẦU XỬ LÝ DỮ LIỆU - Tổng số dòng ban đầu: {total_initial}")
    print("=" * 65)

    # ---------------------------------------------------------------------
    # BƯỚC 1: Sàng lọc đối tượng (Q0, Q1, Q2, Q3)
    # ---------------------------------------------------------------------
    mask_screening = (
        (df_raw['Q0. Bạn có đồng ý tham gia khảo sát này không?'] == 'Đồng ý tham gia') &
        (df_raw['Q1. Hiện nay bạn có đang là sinh viên đại học hoặc cao đẳng tại Việt Nam không?'] == 'Có') &
        (df_raw['Q2. Bạn đã đủ 18 tuổi chưa?'] == 'Đã đủ 18 tuổi') &
        (df_raw['Q3. Bạn đã từng sử dụng công cụ AI tạo sinh (ChatGPT, Gemini, Copilot, Claude, DeepSeek, …) cho việc học tập chưa?'].str.startswith('Có', na=False))
    )
    df = df_raw[mask_screening].copy()
    removed_step1 = current_count - len(df)
    current_count = len(df)
    print(f"[Bước 1] Lọc đối tượng (Q0–Q3)     : Đã xóa {removed_step1:2d} dòng  ==> Còn lại: {current_count:3d} dòng")

    # ---------------------------------------------------------------------
    # Chuẩn hóa dữ liệu & Mã hóa tên cột (Tách riêng PU1, PU2, PU3, PU4,...)
    # ---------------------------------------------------------------------
    def parse_likert(val):
        if pd.isna(val):
            return np.nan
        val_str = str(val).strip()
        if val_str[0].isdigit():
            return int(val_str[0])
        return np.nan

    col_mapping = {
        'Q4. Giới tính của bạn?': 'GioiTinh',
        'Q5. Bạn đang học năm thứ mấy?': 'NamHoc',
        
        # PU - Perceived Usefulness
        'Nhận định nhóm 1/7 [AI tạo sinh là công cụ hữu ích cho việc học của tôi.]': 'PE1',
        'Nhận định nhóm 1/7 [AI tạo sinh giúp tôi hoàn thành những nhiệm vụ học tập quan trọng đối với tôi.]': 'PE2',
        'Nhận định nhóm 1/7 [AI tạo sinh giúp tôi hoàn thành bài tập và các nhiệm vụ học tập nhanh hơn.]': 'PE3',
        'Nhận định nhóm 1/7 [Các tính năng của AI tạo sinh góp phần nâng cao năng suất học tập của tôi.]': 'PE4',
        
        # PEOU - Perceived Ease of Use
        'Nhận định nhóm 2/7 [Tôi thấy việc học cách dùng AI tạo sinh dễ dàng.]': 'EE1',
        'Nhận định nhóm 2/7 [Giao diện của AI tạo sinh thân thiện với người dùng.]': 'EE2',
        'Nhận định nhóm 2/7 [Việc trao đổi với AI tạo sinh rõ ràng và dễ hiểu đối với tôi.]': 'EE3',
        'Nhận định nhóm 2/7 [Tôi có thể nhanh chóng trở nên thành thạo khi dùng AI tạo sinh.]': 'EE4',
        
        # SI - Social Influence
        'Nhận định nhóm 3/7 [Những người có vai trò quan trọng trong cuộc sống của tôi cho rằng tôi nên dùng AI tạo sinh khi học.]': 'SI1',
        'Nhận định nhóm 3/7 [Những người có ảnh hưởng đến hành vi của tôi khuyên tôi nên dùng AI tạo sinh khi học.]': 'SI2',
        'Nhận định nhóm 3/7 [Sự đồng tình của các bạn học ảnh hưởng đến quyết định dùng AI tạo sinh để học của tôi.]': 'SI3',
        
        # FC - Facilitating Conditions
        'Nhận định nhóm 4/7 [Tôi có đủ các nguồn lực cần thiết (thiết bị, kết nối Internet, tài khoản) để dùng AI tạo sinh khi học.]': 'FC1',
        'Nhận định nhóm 4/7 [Tôi có đủ kiến thức cần thiết để dùng AI tạo sinh khi học.]': 'FC2',
        'Nhận định nhóm 4/7 [AI tạo sinh phù hợp với các công nghệ, công cụ khác mà tôi đang dùng để học.]': 'FC3',
        'Nhận định nhóm 4/7 [Khi gặp khó khăn lúc dùng AI tạo sinh, tôi có thể dễ dàng nhận được sự hỗ trợ (từ bạn bè, giảng viên hoặc nhà trường).]': 'FC4',
        
        # HM - Hedonic Motivation
        'Nhận định nhóm 5/7 [Tôi thấy thích thú khi dùng AI tạo sinh để học.]': 'HM1',
        'Nhận định nhóm 5/7 [Tính tương tác của AI tạo sinh khiến việc học của tôi trở nên giải trí.]': 'HM2',
        'Nhận định nhóm 5/7 [Tôi thấy vui khi dùng AI tạo sinh để học.]': 'HM3',
        
        # Attention Check 1
        'Câu kiểm tra sự chú ý 1 [Với câu này, xin bạn chọn mức 4 (Đồng ý).]': 'ATT1',
        
        # HB - Habit
        'Nhận định nhóm 6/7 [Dùng AI tạo sinh khi học đã trở thành thói quen của tôi.]': 'HB1',
        'Nhận định nhóm 6/7 [Tôi dùng AI tạo sinh khi học một cách tự động, không cần suy nghĩ nhiều.]': 'HB2',
        'Nhận định nhóm 6/7 [Tôi cảm thấy mình cần phải dùng AI tạo sinh khi học.]': 'HB3',
        'Nhận định nhóm 6/7 [Dùng AI tạo sinh đã trở nên tự nhiên trong các nhiệm vụ học tập của tôi.]': 'HB4',
        
        # TR - Trust
        'Nhận định nhóm 7/7 [AI tạo sinh đáng tin cậy và có thể dựa vào được.]': 'TR1',
        'Nhận định nhóm 7/7 [AI tạo sinh có đủ năng lực cung cấp thông tin và hướng dẫn mà tôi cần cho việc học.]': 'TR2',
        'Nhận định nhóm 7/7 [AI tạo sinh đáng dựa vào khi cung cấp thông tin nhất quán và ổn định.]': 'TR3',
        
        # BI - Behavioral Intention
        'Nhận định về ý định sử dụng trong tương lai [Tôi dự định tiếp tục dùng AI tạo sinh để học trong thời gian tới.]': 'BI1',
        'Nhận định về ý định sử dụng trong tương lai [Tôi quyết tâm dùng AI tạo sinh như một công cụ cho việc học của mình.]': 'BI2',
        'Nhận định về ý định sử dụng trong tương lai [Tôi sẵn sàng dùng AI tạo sinh cho việc học trong tương lai.]': 'BI3',
        
        # Attention Check 2
        'Câu kiểm tra sự chú ý 2 [Với câu này, xin bạn chọn mức 2 (Không đồng ý).]': 'ATT2',
        
        # UB - Use Behavior
        'Tần suất sử dụng AI tạo sinh trong học tập [Bạn dùng AI tạo sinh cho các hoạt động học tập của mình với tần suất nào?]': 'UB1',
        'Tần suất sử dụng AI tạo sinh trong học tập [Bạn dùng AI tạo sinh để tìm kiếm thông tin phục vụ bài tập, báo cáo với tần suất nào?]': 'UB2',
        'Tần suất sử dụng AI tạo sinh trong học tập [Bạn dùng AI tạo sinh để gợi ý ý tưởng cho bài tập với tần suất nào?]': 'UB3',
        'Tần suất sử dụng AI tạo sinh trong học tập [Bạn đưa AI tạo sinh vào quá trình thực hiện bài tập, báo cáo của mình với tần suất nào?]': 'UB4',
    }

    df = df.rename(columns=col_mapping)
    df['ID'] = range(1, len(df) + 1)

    # Mã hóa nhân khẩu học
    gender_map = {'Nam': 1, 'Nữ': 2, 'Không muốn trả lời': 3}
    df['GioiTinh'] = df['GioiTinh'].map(gender_map).fillna(3).astype(int)

    namhoc_map = {'Năm 1': 1, 'Năm 2': 2, 'Năm 3': 3, 'Năm 4': 4, 'Năm 5 trở lên': 5}
    df['NamHoc'] = df['NamHoc'].map(namhoc_map).fillna(0).astype(int)

    likert_cols = [
        'PE1', 'PE2', 'PE3', 'PE4', 'EE1', 'EE2', 'EE3', 'EE4',
        'SI1', 'SI2', 'SI3', 'FC1', 'FC2', 'FC3', 'FC4', 'HM1', 'HM2', 'HM3',
        'ATT1', 'HB1', 'HB2', 'HB3', 'HB4', 'TR1', 'TR2', 'TR3',
        'BI1', 'BI2', 'BI3', 'ATT2', 'UB1', 'UB2', 'UB3', 'UB4'
    ]

    for col in likert_cols:
        df[col] = df[col].apply(parse_likert)

    # ---------------------------------------------------------------------
    # BƯỚC 2: Kiểm tra câu sự chú ý (ATT1=4, ATT2=2)
    # ---------------------------------------------------------------------
    mask_att = (df['ATT1'] == 4) & (df['ATT2'] == 2)
    df = df[mask_att].copy()
    removed_step2 = current_count - len(df)
    current_count = len(df)
    print(f"[Bước 2] Lọc câu chú ý (ATT1/ATT2)  : Đã xóa {removed_step2:2d} dòng  ==> Còn lại: {current_count:3d} dòng")

    pls_likert_cols = [c for c in likert_cols if c not in ['ATT1', 'ATT2']]

    # ---------------------------------------------------------------------
    # BƯỚC 3: Lọc phiếu một màu (Straight-lining: SD = 0)
    # ---------------------------------------------------------------------
    sd_series = df[pls_likert_cols].std(axis=1)
    mask_straight = (sd_series == 0)
    df = df[~mask_straight].copy()
    removed_step3 = current_count - len(df)
    current_count = len(df)
    print(f"[Bước 3] Lọc một màu (Straight-line): Đã xóa {removed_step3:2d} dòng  ==> Còn lại: {current_count:3d} dòng")

    # ---------------------------------------------------------------------
    # BƯỚC 4: Lọc giá trị thiếu (> 15% số câu)
    # ---------------------------------------------------------------------
    missing_ratio = df[pls_likert_cols].isna().sum(axis=1) / len(pls_likert_cols)
    mask_missing = missing_ratio > 0.15
    df = df[~mask_missing].copy()
    removed_step4 = current_count - len(df)
    current_count = len(df)
    print(f"[Bước 4] Lọc khuyết ô (> 15%)      : Đã xóa {removed_step4:2d} dòng  ==> Còn lại: {current_count:3d} dòng")

    # ---------------------------------------------------------------------
    # TỔNG KẾT VÀ XUẤT FILE CSV
    # ---------------------------------------------------------------------
    print("=" * 65)
    print(f" KẾT QUẢ CUỐI CÙNG: Giữ lại {current_count} / {total_initial} dòng (Tổng xóa: {total_initial - current_count} dòng)")
    print("=" * 65)

    final_cols = ['ID', 'GioiTinh', 'NamHoc'] + pls_likert_cols
    df_final = df[final_cols].astype(int)
    df_final.to_csv(output_file, index=False, encoding='utf-8')
    print(f"-> Đã xuất file thành công: {output_file}\n")

    return df_final

# Chạy tiền xử lý
df_clean = preprocess_survey_data('data.csv')