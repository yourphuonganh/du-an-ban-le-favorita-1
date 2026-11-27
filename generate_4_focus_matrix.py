import os
import textwrap
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs("figures", exist_ok=True)

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'
fig, ax = plt.subplots(figsize=(16, 11), dpi=300)

ax.set_xlim(0, 2)
ax.set_ylim(0, 2)
ax.invert_yaxis()

# 4 Trọng tâm đúng 100% nguyên văn của người dùng
focus_data = {
    (0, 0): {
        "code": "NHÓM AX",
        "tag": "HÀNG THIẾT YẾU, ỔN ĐỊNH",
        "items": "Grocery, Beverages",
        "strategy": "Áp dụng tiếp tế tự động liên tục duy trì tồn kho an toàn tối thiểu.",
        "bg": "#f0fdf4",
        "border": "#16a34a",
        "text_color": "#14532d",
        "tag_bg": "#dcfce7",
        "strat_bg": "#ffffff",
        "role": "HÀNG CHỦ LỰC"
    },
    (0, 1): {
        "code": "NHÓM AY",
        "tag": "HÀNG TƯƠI SỐNG HẠN NGẮN",
        "items": "Meats, Produce",
        "strategy": "Dùng mô hình học máy dự báo động theo chu kỳ 48 giờ để giảm tỷ lệ hao hụt.",
        "bg": "#fff7ed",
        "border": "#ea580c",
        "text_color": "#7c2d12",
        "tag_bg": "#ffedd5",
        "strat_bg": "#ffffff",
        "role": "KIỂM SOÁT HAO HỤT"
    },
    (1, 0): {
        "code": "NHÓM AZ",
        "tag": "HÀNG MÙA VỤ, LỄ HỘI",
        "items": "Celebration",
        "strategy": "Quản trị theo mô hình Newsvendor (ký hợp đồng bao tiêu và cam kết trả lại hàng tồn).",
        "bg": "#faf5ff",
        "border": "#9333ea",
        "text_color": "#581c87",
        "tag_bg": "#f3e8ff",
        "strat_bg": "#ffffff",
        "role": "QUẢN TRỊ MÙA VỤ"
    },
    (1, 1): {
        "code": "NHÓM CZ",
        "tag": "HÀNG CHẬM LUÂN CHUYỂN",
        "items": "Books, Baby Care",
        "strategy": "Ứng dụng chuỗi cung ứng kéo (Just-in-Time) hoặc bán hàng đa kênh (Click & Collect), không lưu kho an toàn tại điểm bán.",
        "bg": "#f8fafc",
        "border": "#475569",
        "text_color": "#0f172a",
        "tag_bg": "#e2e8f0",
        "strat_bg": "#ffffff",
        "role": "TINH GỌN TỒN KHO"
    }
}

pad = 0.045
card_w = 1.0 - 2 * pad
card_h = 1.0 - 2 * pad

for (r, c), data in focus_data.items():
    x = c + pad
    y = r + pad
    
    # 1. Thẻ chính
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
    badge_w = 0.38
    badge_h = 0.052
    badge_x = x + card_w - badge_w - 0.035
    badge_y = y + 0.038
    badge_box = patches.FancyBboxPatch(
        (badge_x, badge_y), badge_w, badge_h,
        boxstyle="round,pad=0.006,rounding_size=0.02",
        facecolor=data["border"],
        edgecolor="none",
        zorder=4
    )
    ax.add_patch(badge_box)
    ax.text(badge_x + badge_w / 2, badge_y + badge_h / 2, data["role"],
            color="white", fontsize=8.5, fontweight='bold', ha='center', va='center', zorder=5)
    
    # 3. Header Mã nhóm
    ax.text(x + 0.045, y + 0.075, data["code"],
            fontsize=20, fontweight='bold', color=data["text_color"], va='center', zorder=3)
    
    # 4. Hộp phân loại tính chất
    tag_box = patches.FancyBboxPatch(
        (x + 0.04, y + 0.125), card_w - 0.08, 0.072,
        boxstyle="round,pad=0.005,rounding_size=0.015",
        facecolor=data["tag_bg"],
        edgecolor=data["border"],
        linewidth=1.0,
        zorder=3
    )
    ax.add_patch(tag_box)
    ax.text(x + 0.065, y + 0.161, f"PHÂN LOẠI: {data['tag']}",
            fontsize=10.5, fontweight='bold', color=data["text_color"], va='center', zorder=4)
    
    # 5. Khối Ngành hàng đại diện
    ax.text(x + 0.045, y + 0.245, "Ngành hàng đại diện:",
            fontsize=9.8, fontweight='bold', color="#475569", va='top', zorder=3)
    ax.text(x + 0.045, y + 0.288, data["items"],
            fontsize=13.0, fontweight='bold', color=data["text_color"], va='top', zorder=3)
    
    # 6. Đường phân cách ngang
    ax.plot([x + 0.04, x + card_w - 0.04], [y + 0.355, y + 0.355],
            color=data["border"], lw=1.2, alpha=0.35, zorder=3)
    
    # 7. Khối Chiến lược Quản trị Tồn kho & Tiếp tế
    ax.text(x + 0.045, y + 0.395, "CHIẾN LƯỢC QUẢN TRỊ TỒN KHO & TIẾP TẾ:",
            fontsize=10.0, fontweight='bold', color="#1e293b", va='top', zorder=3)
    
    # Hộp chứa nội dung chiến lược viền mềm
    strat_h = 0.42
    strat_box = patches.FancyBboxPatch(
        (x + 0.04, y + 0.44), card_w - 0.08, strat_h,
        boxstyle="round,pad=0.01,rounding_size=0.025",
        facecolor="white",
        edgecolor=data["border"],
        linewidth=1.5,
        zorder=3
    )
    ax.add_patch(strat_box)
    
    # Cột màu nhấn dọc (Accent bar) bên trái hộp chiến lược
    accent_bar = patches.FancyBboxPatch(
        (x + 0.04, y + 0.44), 0.018, strat_h,
        boxstyle="round,pad=0.002,rounding_size=0.008",
        facecolor=data["border"],
        edgecolor="none",
        zorder=4
    )
    ax.add_patch(accent_bar)
    
    # Nội dung chiến lược đúng nguyên văn của người dùng, căn chỉnh rộng rãi
    wrapped_strat = textwrap.fill(data["strategy"], width=42)
    ax.text(x + 0.085, y + 0.53, wrapped_strat,
            fontsize=11.2, color="#0f172a", va='top', linespacing=1.65, zorder=5)

# Tiêu đề chính
plt.suptitle("MA TRẬN CHIẾN LƯỢC TỒN KHO KẾT HỢP ABC-XYZ",
             fontsize=16.5, fontweight='bold', color='#0f172a', y=0.985)
ax.set_title("Tái cấu trúc danh mục chuỗi siêu thị bán lẻ theo 4 nhóm trọng tâm",
             fontsize=11.0, color='#475569', pad=25)

ax.set_xticks([])
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)

plt.tight_layout(rect=[0.02, 0.01, 0.98, 0.96])

output_path = "figures/ma_tran_4_trong_tam_abc_xyz.png"
plt.savefig(output_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"✅ Hoàn thiện 100% biểu đồ tinh tế, sạch đẹp: {output_path}")
