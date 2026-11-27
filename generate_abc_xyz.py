import os
import textwrap
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Tạo thư mục figures nếu chưa có
os.makedirs("figures", exist_ok=True)

# Thiết lập figure và font
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'
fig, ax = plt.subplots(figsize=(16.5, 11.5), dpi=300)

# Cấu hình trục
ax.set_xlim(0, 3)
ax.set_ylim(0, 3)
ax.invert_yaxis()  # Dòng A ở trên cùng (0 đến 1)

# Dữ liệu 9 ô ma trận ABC-XYZ
matrix_data = {
    (0, 0): {
        "code": "NHÓM AX",
        "tag": "HÀNG THIẾT YẾU — DOANH THU CAO, ỔN ĐỊNH",
        "items": "Grocery I, Beverages, Cleaning",
        "badge": "TRỌNG TÂM CHIẾN LƯỢC",
        "badge_bg": "#15803d",
        "strategy": [
            "• Áp dụng tiếp tế tự động liên tục (VMI / Continuous Replenishment)",
            "• Duy trì mức tồn kho an toàn (Safety Stock) ở mức tối thiểu",
            "• Đặt hàng theo lô nhỏ, tần suất cao (hàng ngày / 2 ngày một lần)",
            "• Giảm thiểu chi phí vốn lưu động và chống chiếm dụng quầy kệ"
        ],
        "bg": "#f0fdf4",
        "border": "#16a34a",
        "text_color": "#14532d",
        "highlight": True
    },
    (0, 1): {
        "code": "NHÓM AY",
        "tag": "HÀNG TƯƠI SỐNG — HẠN NGẮN, BIẾN ĐỘNG VỪA",
        "items": "Meats, Poultry, Produce, Dairy, Deli",
        "badge": "RỦI RO HAO HỤT CAO",
        "badge_bg": "#c2410c",
        "strategy": [
            "• Dùng mô hình học máy dự báo động theo chu kỳ 48 giờ",
            "• Tối ưu thời gian luân chuyển quầy, giảm tỷ lệ hư hỏng / hủy hàng",
            "• Xuất hàng nghiêm ngặt theo hạn sử dụng (FEFO)",
            "• Áp dụng chiết khấu giảm giá động giờ chót (Dynamic Markdown)"
        ],
        "bg": "#fff7ed",
        "border": "#ea580c",
        "text_color": "#7c2d12",
        "highlight": True
    },
    (0, 2): {
        "code": "NHÓM AZ",
        "tag": "HÀNG MÙA VỤ — DOANH THU CAO, BIẾN ĐỘNG MẠNH",
        "items": "Celebration, Liquor, Wine (Dịp Lễ / Tết)",
        "badge": "RỦI RO TỒN DƯ MÙA VỤ",
        "badge_bg": "#7e22ce",
        "strategy": [
            "• Quản trị theo mô hình Newsvendor (Bài toán người bán báo vụ mùa)",
            "• Ký hợp đồng bao tiêu và cam kết trả lại hàng tồn cho nhà cung cấp",
            "• Đặt hàng tập trung một lần cho toàn bộ chiến dịch lễ hội",
            "• Lên kế hoạch xả kho / bán thanh lý ngay sau khi kết thúc đợt"
        ],
        "bg": "#faf5ff",
        "border": "#9333ea",
        "text_color": "#581c87",
        "highlight": True
    },
    (1, 0): {
        "code": "NHÓM BX",
        "tag": "DOANH THU TRUNG BÌNH — NHU CẦU ỔN ĐỊNH",
        "items": "Personal Care, Bread / Bakery, Eggs",
        "badge": "",
        "badge_bg": "",
        "strategy": [
            "• Áp dụng kiểm soát tồn kho định kỳ cố định (Periodic Review)",
            "• Thiết lập điểm đặt hàng tự động (Reorder Point - ROP)",
            "• Duy trì mức tồn kho đệm an toàn trung bình để ổn định chi phí"
        ],
        "bg": "#f8fafc",
        "border": "#94a3b8",
        "text_color": "#1e293b",
        "highlight": False
    },
    (1, 1): {
        "code": "NHÓM BY",
        "tag": "DOANH THU TRUNG BÌNH — BIẾN ĐỘNG THEO ĐỢT",
        "items": "Frozen Foods, Seafood, Prepared Foods",
        "badge": "",
        "badge_bg": "",
        "strategy": [
            "• Dự báo nhu cầu kết hợp lịch trình xúc tiến / khuyến mãi",
            "• Tăng lượng đệm an toàn vào các dịp cuối tuần và đầu tháng",
            "• Điều phối hàng hóa linh hoạt giữa các chi nhánh lân cận"
        ],
        "bg": "#f8fafc",
        "border": "#94a3b8",
        "text_color": "#1e293b",
        "highlight": False
    },
    (1, 2): {
        "code": "NHÓM BZ",
        "tag": "DOANH THU TRUNG BÌNH — NHU CẦU BẤT THƯỜNG",
        "items": "Home & Kitchen I, Hardware, School Supplies",
        "badge": "",
        "badge_bg": "",
        "strategy": [
            "• Lưu kho tập trung tại Trung tâm phân phối vùng (Regional DC)",
            "• Siêu thị chỉ trưng bày mẫu, giao từ tổng kho khi có đơn hàng",
            "• Đặt hàng theo lô nhỏ khi có tín hiệu nhu cầu thực tế"
        ],
        "bg": "#f8fafc",
        "border": "#94a3b8",
        "text_color": "#1e293b",
        "highlight": False
    },
    (2, 0): {
        "code": "NHÓM CX",
        "tag": "DOANH THU THẤP — NHU CẦU ĐỀU ĐẶN",
        "items": "Stationery, Magazines, Pet Supplies",
        "badge": "",
        "badge_bg": "",
        "strategy": [
            "• Đặt hàng số lượng lớn theo mô hình EOQ (1 - 2 lần mỗi quý)",
            "• Chấp nhận lượng tồn kho cao để tối thiểu hóa chi phí đặt hàng",
            "• Tối giản hóa quy trình kiểm kê, giảm chi phí nhân công quản lý"
        ],
        "bg": "#f8fafc",
        "border": "#94a3b8",
        "text_color": "#1e293b",
        "highlight": False
    },
    (2, 1): {
        "code": "NHÓM CY",
        "tag": "DOANH THU THẤP — BIẾN ĐỘNG VỪA PHẢI",
        "items": "Lawn & Garden, Auto Accessories, Beauty",
        "badge": "",
        "badge_bg": "",
        "strategy": [
            "• Tinh gọn danh mục, loại bỏ các mã SKU trùng lặp hiệu quả kém",
            "• Chỉ đặt hàng gối đầu khi số lượng tồn chạm ngưỡng cảnh báo",
            "• Đàm phán hình thức ký gửi hàng hóa với nhà cung cấp"
        ],
        "bg": "#f8fafc",
        "border": "#94a3b8",
        "text_color": "#1e293b",
        "highlight": False
    },
    (2, 2): {
        "code": "NHÓM CZ",
        "tag": "HÀNG CHẬM LUÂN CHUYỂN — BẤT THƯỜNG, ĐUÔI DÀI",
        "items": "Books, Baby Care, Ladieswear, Electronics",
        "badge": "TỐI ƯU VỐN LƯU ĐỘNG",
        "badge_bg": "#334155",
        "strategy": [
            "• Ứng dụng chuỗi cung ứng kéo (Pull Supply Chain / Just-in-Time)",
            "• Bán hàng đa kênh: Đặt trực tuyến nhận tại quầy (Click & Collect)",
            "• TUYỆT ĐỐI KHÔNG lưu kho an toàn tại điểm bán / siêu thị nhỏ",
            "• Điều phối trực tiếp từ kho trung tâm hoặc Dropshipping đối tác"
        ],
        "bg": "#f1f5f9",
        "border": "#475569",
        "text_color": "#0f172a",
        "highlight": True
    }
}

# Vẽ 9 thẻ ma trận
pad_x = 0.035
pad_y = 0.045
for (r, c), data in matrix_data.items():
    x = c + pad_x
    y = r + pad_y
    w = 1.0 - 2 * pad_x
    h = 1.0 - 2 * pad_y
    
    # Bo góc & màu nền thẻ
    box = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.015,rounding_size=0.035",
        linewidth=2.5 if data["highlight"] else 1.2,
        edgecolor=data["border"],
        facecolor=data["bg"],
        zorder=2
    )
    ax.add_patch(box)
    
    # Header Mã nhóm (e.g. NHÓM AX)
    ax.text(x + 0.04, y + 0.065, data["code"],
            fontsize=13.5, fontweight='bold', color=data["text_color"], va='top', zorder=3)
    
    # Pill Badge (nếu là ô highlight) đặt ngay bên cạnh Mã nhóm
    if data["badge"]:
        badge_x = x + 0.38
        badge_y = y + 0.028
        badge_w = 0.50
        badge_h = 0.05
        badge_box = patches.FancyBboxPatch(
            (badge_x, badge_y), badge_w, badge_h,
            boxstyle="round,pad=0.006,rounding_size=0.02",
            facecolor=data["badge_bg"],
            edgecolor="none",
            zorder=4
        )
        ax.add_patch(badge_box)
        ax.text(badge_x + badge_w / 2, badge_y + badge_h / 2, data["badge"],
                color="white", fontsize=7.2, fontweight='bold', ha='center', va='center', zorder=5)

    # Tag phân loại tính chất
    ax.text(x + 0.04, y + 0.135, data["tag"],
            fontsize=7.8, fontweight='bold', color="#475569", va='top', zorder=3)
    
    # Ngành hàng tiêu biểu
    ax.text(x + 0.04, y + 0.188, f"Mặt hàng tiêu biểu: {data['items']}",
            fontsize=8.2, style='italic', fontweight='bold', color=data["text_color"], va='top', zorder=3)
    
    # Đường gạch ngang phân cách
    ax.plot([x + 0.035, x + w - 0.035], [y + 0.228, y + 0.228], color=data["border"], lw=0.9, alpha=0.45, zorder=3)
    
    # Tiêu đề mục chiến lược
    ax.text(x + 0.04, y + 0.255, "Chiến lược Quản trị Tồn kho & Cung ứng:",
            fontsize=7.8, fontweight='bold', color="#334155", va='top', zorder=3)
    
    # Nội dung chiến lược từng dòng (có wrap nếu cần)
    curr_y = y + 0.30
    for line in data["strategy"]:
        wrapped = textwrap.fill(line, width=48)
        ax.text(x + 0.04, curr_y, wrapped,
                fontsize=7.6, color="#0f172a", va='top', linespacing=1.25, zorder=3)
        curr_y += 0.032 * (wrapped.count('\n') + 1) + 0.022

# Nhãn trục X (XYZ) - đặt cách xa box để không bị chồng lấn
xyz_labels = [
    ("X: Nhu cầu Rất Ổn định", "Hệ số biến thiên CV ≤ 0.5 | Khả năng dự báo rất cao"),
    ("Y: Nhu cầu Biến động Vừa", "0.5 < CV ≤ 1.0 | Phụ thuộc chu kỳ mùa vụ"),
    ("Z: Nhu cầu Rất Bất thường", "CV > 1.0 | Khó dự báo, gián đoạn / theo sự kiện")
]
for c in range(3):
    ax.text(c + 0.5, -0.11, xyz_labels[c][0], fontsize=11, fontweight='bold', ha='center', va='bottom', color='#0f172a')
    ax.text(c + 0.5, -0.045, xyz_labels[c][1], fontsize=8.0, ha='center', va='bottom', color='#64748b')

# Nhãn trục Y (ABC)
abc_labels = [
    ("NHÓM A", "Chiếm ~80% Doanh số\n(Doanh thu cao nhất)"),
    ("NHÓM B", "Chiếm ~15% Doanh số\n(Doanh thu trung bình)"),
    ("NHÓM C", "Chiếm ~5% Doanh số\n(Doanh số thấp / Đuôi dài)")
]
for r in range(3):
    ax.text(-0.045, r + 0.40, abc_labels[r][0], fontsize=11.5, fontweight='bold', ha='right', va='center', color='#0f172a')
    ax.text(-0.045, r + 0.58, abc_labels[r][1], fontsize=8.0, ha='right', va='center', color='#64748b')

# Tiêu đề trục lớn
fig.text(0.53, 0.942, "MỨC ĐỘ BIẾN ĐỘNG NHU CẦU & KHẢ NĂNG DỰ BÁO (PHÂN TÍCH XYZ)",
         ha='center', fontsize=11.5, fontweight='bold', color='#1e3a8a')
fig.text(0.015, 0.52, "MỨC ĐỘ ĐÓNG GÓP DOANH THU — NGUYÊN LÝ PARETO (PHÂN TÍCH ABC)",
         va='center', rotation=90, fontsize=11.5, fontweight='bold', color='#1e3a8a')

# Tiêu đề chính biểu đồ
plt.suptitle("MA TRẬN CHIẾN LƯỢC TỒN KHO KẾT HỢP ABC-XYZ CHO CHUỖI SIÊU THỊ BÁN LẺ",
             fontsize=14.5, fontweight='bold', color='#0f172a', y=0.985)
ax.set_title("Tái cấu trúc 33 nhóm ngành hàng — Tối ưu hóa Chuỗi cung ứng, Giảm thiểu Hao hụt & Khơi thông Vốn lưu động",
             fontsize=9.8, color='#475569', pad=48)

# Bỏ viền trục và ticks
ax.set_xticks([])
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)

plt.tight_layout(rect=[0.05, 0.02, 0.98, 0.92])

# Lưu file ảnh chất lượng cao
output_path = "figures/ma_tran_abc_xyz.png"
plt.savefig(output_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"✅ Hoàn thiện 100% biểu đồ ma trận tồn kho: {output_path}")
