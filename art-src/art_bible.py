"""ART BIBLE — chuẩn mỹ thuật chung cho mọi prompt Codex vẽ công trình (người dùng 17/11/2026: "vẽ cho đẹp").

Vấn đề: Codex vẽ ô ~512 px nhưng game hiện mỗi công trình chỉ ~40-90 px (2x) → thu nhỏ 6-8 lần. Viền mảnh, chi tiết
nhỏ, hoa văn lặp, chuyển màu đều biến mất hoặc nhoè thành vệt xám. Nguyên tắc (theo skill game-art-audio: thiết kế ở
đúng cỡ hiển thị, đọc bằng tương phản ĐỘ SÁNG hơn là màu, dáng hình rõ, bảng màu hạn chế, tránh chi tiết thừa):

1. Viền vừa (~4 px ở cỡ ô; bản đầu 8 px trông quá hoạt hình) — hậu kỳ polish() tô thêm viền 1 px.
2. Mỗi chất liệu 4-5 tông phẳng (sáng / vừa / tối), sáng từ trên trái; KHÔNG gradient, nhiễu, bóng kiểu ảnh chụp.
3. Tương phản độ sáng giữa mái / tường / cửa (cửa tối trên tường sáng hoặc ngược lại) để nhìn nhỏ vẫn đọc được.
4. Bỏ chi tiết vụn (quá nhỏ để thấy), nhưng địa danh thật giữ đúng số tầng / tháp / cửa như ảnh.
5. Dáng hình riêng, nhận ra ngay khi chỉ còn bóng đen.
6. SÁT THẬT (người dùng 17/11/2026 chọn "vẽ sát ảnh hơn" sau khi xem bản viền dày): tỉ lệ thật, màu thật lấy từ
   ảnh, không phóng đại kiểu hoạt hình; tấm vẽ theo ảnh thêm PHOTO_FIDELITY (giữ tỉ lệ từng phần, số tầng / cửa).

Hậu kỳ bổ sung trong build_province.polish(): bù tương phản / độ bão hoà, 24 màu, viền trong 1 px màu mực.
"""

STYLE = (
    "detailed 2D game art in the look of the reference but CLOSE TO REALITY: realistic proportions and the true"
    " real-world colours and materials (no cartoon exaggeration, no squashed or chubby shapes, no candy colours);"
    " a clean medium dark outline (about 4 px) around the object; flat shading with 4 to 5 tones per material, light"
    " from the upper left; light texture on brick, stone, tile and wood is fine but no noise and no photo-like shading;"
    " it will be shown small (about 40 to 90 pixels wide), so keep the main masses, roof and openings clear with good"
    " light/dark contrast and leave out tiny clutter"
)

# thêm cho tấm vẽ theo ẢNH THẬT (make_ref_prompts): người dùng 17/11/2026 chê bản art bible đầu "không thật lắm"
PHOTO_FIDELITY = (
    "Copy each photo closely: keep the exact proportions of every part (height-to-width ratio of the whole building"
    " and of each tower, spire, roof and wing: a very tall slim tower must stay very tall and slim), the exact number of"
    " storeys, tiers, bays, columns and windows, and the real colours sampled from the photo (do not brighten or change"
    " hues). Only simplify what is too small to see."
)
