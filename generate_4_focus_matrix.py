import os
import textwrap
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs("figures", exist_ok=True)

# Cấu hình font sạch sẽ, không dùng emoji tránh lỗi glyph
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'
fig, ax = plt.subplots(figsize=(17, 12), dpi=300)

ax.set_xlim(0, 2)
ax.set_ylim(0, 2)
ax.invert_yaxis()

# 4 Trọng tâm chiến lược cốt lõi
focus_quadrants = {
    (0, 0): {
        "code": "NHÓM AX",
        "badge": "TRỌNG TÂM DOANH THU (A × X)",
        "badge_bg": "#15803d",
        "subtitle": "HÀNG THIẾT YẾU, ỔN ĐỊNH — TIẾP TẾ TỰ ĐỘNG LIÊN TỤC",
        "coords": "Phân loại A (Doanh thu chủ lực ~71.8%)  |  Phân loại X (CV ≤ 0.5 — Dự báo rất chuẩn)",
        "items": "Grocery I, Beverages, Cleaning (Tạp phẩm khô & Đồ uống đóng chai)",
        "nature": "Tần suất mua sắm hàng ngày, biên độ dao động thấp, vòng quay vốn rất nhanh.",
        "strategies": [
            "Áp dụng cơ chế tiếp tế tự động liên tục (VMI / Continuous Replenishment).",
            "Duy trì mức tồn kho an toàn (Safety Stock) ở ngưỡng tối thiểu (1 - 2 ngày bán).",
            "Thiết lập lịch giao hàng theo lô nhỏ với tần suất cao (hàng ngày) từ nhà cung cấp.",
            "Giải phóng tối đa vốn lưu động và triệt tiêu lãng phí diện tích quầy kệ siêu thị."
        ],
        "bg": "#f0fdf4",
        "border": "#16a34a",
        "header_color": "#14532d",
        "strip_bg": "#dcfce7"
    },
    (0, 1): {
        "code": "NHÓM AY",
        "badge": "RỦI RO HAO HỤT CAO (A × Y)",
        "badge_bg": "#c2410c",
        "subtitle": "HÀNG TƯƠI SỐNG HẠN NGẮN — DỰ BÁO ĐỘNG HỌC MÁY 48H",
        "coords": "Phân loại A (Doanh số tươi sống ~10-15%)  |  Phân loại Y (CV 0.5 - 1.0 — Biến động vừa)",
        "items": "Meats, Poultry, Produce, Dairy, Deli (Thịt, gia cầm, rau củ quả, sữa tươi)",
        "nature": "Vòng đời sản phẩm cực ngắn (24 - 72 giờ), chịu chi phối mạnh bởi ngày cuối tuần.",
        "strategies": [
            "Dùng mô hình học máy (Machine Learning) dự báo động theo chu kỳ siêu ngắn 48 giờ.",
            "Tối thiểu hóa thời gian lưu quầy để cắt giảm triệt để tỷ lệ hư hỏng và hủy hàng.",
            "Thực hiện nghiêm ngặt nguyên tắc xuất kho hạn ngắn trước (First-Expired, First-Out - FEFO).",
            "Kích hoạt chính sách chiết khấu động giờ chót (Dynamic Markdown) vào khung giờ cuối ngày."
        ],
        "bg": "#fff7ed",
        "border": "#ea580c",
        "header_color": "#7c2d12",
        "strip_bg": "#ffedd5"
    },
    (1, 0): {
        "code": "NHÓM AZ",
        "badge": "MÙA VỤ BẤT THƯỜNG (A × Z)",
        "badge_bg": "#7e22ce",
        "subtitle": "HÀNG MÙA VỤ, LỄ HỘI — MÔ HÌNH QUẢN TRỊ NEWSVENDOR",
        "coords": "Phân loại A (Doanh số bùng nổ theo đợt)  |  Phân loại Z (CV > 1.0 — Biến động cực đoan)",
        "items": "Celebration, Liquor, Wine (Trang trí tiệc, bia rượu, bánh kẹo quà biếu lễ tết)",
        "nature": "Nhu cầu đóng băng ngày thường, bùng nổ gấp 5 - 10 lần vào các dịp Lễ Tết / Sự kiện.",
        "strategies": [
            "Quản trị danh mục theo mô hình Newsvendor (Bài toán người bán báo mùa vụ).",
            "Ký hợp đồng bao tiêu với nhà cung cấp kèm cam kết hoàn trả tồn kho sau mùa lễ.",
            "Đặt hàng tập trung một lần duy nhất cho toàn bộ chiến dịch trước ngày lễ 2 tuần.",
            "Kích hoạt chiến dịch bán thanh lý, xả kho ngay lập tức sau khi kết thúc đợt cao điểm."
        ],
        "bg": "#faf5ff",
        "border": "#9333ea",
        "header_color": "#581c87",
        "strip_bg": "#f3e8ff"
    },
    (1, 1): {
        "code": "NHÓM CZ",
        "badge": "KHÔNG LƯU KHO TẠI QUẦY (C × Z)",
        "badge_bg": "#334155",
        "subtitle": "HÀNG CHẬM LUÂN CHUYỂN — CHUỖI CUNG ỨNG KÉO & CLICK & COLLECT",
        "coords": "Phân loại C (Doanh thu cực thấp < 1%)  |  Phân loại Z (CV > 1.0 — Nhu cầu đứt quãng)",
        "items": "Books, Baby Care, Ladieswear, Electronics (Sách báo, đồ sơ sinh, thời trang)",
        "nature": "Tỷ lệ ngày không phát sinh bán hàng (Zero-sales) > 90%, nguy cơ tồn kho chết rất cao.",
        "strategies": [
            "Ứng dụng chuỗi cung ứng kéo (Pull Supply Chain / Just-in-Time - JIT).",
            "Triển khai mô hình bán hàng đa kênh: Khách đặt trực tuyến nhận tại quầy (Click & Collect).",
            "TUYỆT ĐỐI KHÔNG lưu trữ tồn kho an toàn tại các siêu thị chi nhánh và điểm bán nhỏ.",
            "Điều phối trực tiếp từ Trung tâm phân phối vùng (RDC) hoặc Dropshipping từ đối tác."
        ],
        "bg": "#f8fafc",
        "border": "#475569",
        "header_color": "#0f172a",
        "strip_bg": "#e2e8f0"
    }
}

pad = 0.045
card_w = 1.0 - 2 * pad
card_h = 1.0 - 2 * pad

for (r, c), data in focus_quadrants.items():
    x = c + pad
    y = r + pad
    
    # 1. Thẻ chính bo góc
    box = patches.FancyBboxPatch(
        (x, y), card_w, card_h,
        boxstyle="round,pad=0.015,rounding_size=0.035",
        linewidth=2.8,
        edgecolor=data["border"],
        facecolor=data["bg"],
        zorder=2
    )
    ax.add_patch(box)
    
    # 2. Pill Badge góc phải
    badge_w = 0.44
    badge_h = 0.050
    badge_x = x + card_w - badge_w - 0.03
    badge_y = y + 0.032
    badge_box = patches.FancyBboxPatch(
        (badge_x, badge_y), badge_w, badge_h,
        boxstyle="round,pad=0.006,rounding_size=0.02",
        facecolor=data["badge_bg"],
        edgecolor="none",
        zorder=4
    )
    ax.add_patch(badge_box)
    ax.text(badge_x + badge_w / 2, badge_y + badge_h / 2, data["badge"],
            color="white", fontsize=8.0, fontweight='bold', ha='center', va='center', zorder=5)
    
    # 3. Header Mã nhóm
    ax.text(x + 0.04, y + 0.068, data["code"],
            fontsize=17, fontweight='bold', color=data["header_color"], va='center', zorder=3)
    
    # 4. Dải thông tin tiêu đề phụ (Strip Box)
    strip_box = patches.FancyBboxPatch(
        (x + 0.035, y + 0.105), card_w - 0.07, 0.082,
        boxstyle="round,pad=0.005,rounding_size=0.015",
        facecolor=data["strip_bg"],
        edgecolor=data["border"],
        linewidth=0.8,
        zorder=3
    )
    ax.add_patch(strip_box)
    
    ax.text(x + 0.05, y + 0.130, data["subtitle"],
            fontsize=9.2, fontweight='bold', color=data["header_color"], va='center', zorder=4)
    ax.text(x + 0.05, y + 0.165, f"[TỌA ĐỘ MA TRẬN]  {data['coords']}",
            fontsize=8.0, fontweight='bold', color="#334155", va='center', zorder=4)
    
    # 5. Khối Ngành hàng & Đặc tính vận hành
    ax.text(x + 0.04, y + 0.220, "Ngành hàng thực tế:",
            fontsize=8.5, fontweight='bold', color="#334155", va='top', zorder=3)
    ax.text(x + 0.22, y + 0.220, data["items"],
            fontsize=8.5, style='italic', fontweight='bold', color=data["header_color"], va='top', zorder=3)
    
    ax.text(x + 0.04, y + 0.260, "Đặc tính vận hành:",
            fontsize=8.5, fontweight='bold', color="#334155", va='top', zorder=3)
    ax.text(x + 0.21, y + 0.260, data["nature"],
            fontsize=8.3, color="#475569", va='top', zorder=3)
    
    # 6. Đường phân cách nét liền
    ax.plot([x + 0.035, x + card_w - 0.035], [y + 0.305, y + 0.305],
            color=data["border"], lw=1.2, alpha=0.5, zorder=3)
    
    # 7. Tiêu đề mục Chiến lược
    ax.text(x + 0.04, y + 0.335, "CHIẾN LƯỢC QUẢN TRỊ TỒN KHO & TIẾP TẾ ĐỀ XUẤT:",
            fontsize=9.0, fontweight='bold', color=data["header_color"], va='top', zorder=3)
    
    # 8. Danh sách 4 giải pháp cụ thể
    bullet_y = y + 0.380
    for i, st in enumerate(data["strategies"]):
        # Vòng tròn số thứ tự
        circ = patches.Circle((x + 0.058, bullet_y + 0.018), 0.016,
                              facecolor=data["badge_bg"], edgecolor="none", zorder=4)
        ax.add_patch(circ)
        ax.text(x + 0.058, bullet_y + 0.018, str(i + 1),
                color="white", fontsize=8.0, fontweight='bold', ha='center', va='center', zorder=5)
        
        # Nội dung giải pháp
        wrapped = textwrap.fill(st, width=54)
        ax.text(x + 0.095, bullet_y, wrapped,
                fontsize=8.5, color="#0f172a", va='top', linespacing=1.28, zorder=3)
        bullet_y += 0.035 * (wrapped.count('\n') + 1) + 0.024

# Tiêu đề chính
plt.suptitle("BỐN (04) TRỌNG TÂM CHIẾN LƯỢC TỒN KHO THEO MA TRẬN KẾT HỢP ABC-XYZ",
             fontsize=15.5, fontweight='bold', color='#0f172a', y=0.985)
ax.set_title("Tái cấu trúc 33 nhóm ngành hàng dựa trên Dữ liệu Thực nghiệm Corporación Favorita (Ecuador)",
             fontsize=10.2, color='#475569', pad=25)

ax.set_xticks([])
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)

plt.tight_layout(rect=[0.02, 0.01, 0.98, 0.96])

output_path = "figures/ma_tran_4_trong_tam_abc_xyz.png"
plt.savefig(output_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"✅ Hoàn thành xuất sắc: {output_path}")
