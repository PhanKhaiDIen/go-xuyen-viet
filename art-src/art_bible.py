"""ART BIBLE — chuẩn mỹ thuật chung cho mọi prompt Codex vẽ công trình (người dùng 17/11/2026: "vẽ cho đẹp").

Vấn đề: Codex vẽ ô ~512 px nhưng game hiện mỗi công trình chỉ ~40-90 px (2x) → thu nhỏ 6-8 lần. Viền mảnh, chi tiết
nhỏ, hoa văn lặp, chuyển màu đều biến mất hoặc nhoè thành vệt xám. Nguyên tắc (theo skill game-art-audio: thiết kế ở
đúng cỡ hiển thị, đọc bằng tương phản ĐỘ SÁNG hơn là màu, dáng hình rõ, bảng màu hạn chế, tránh chi tiết thừa):

1. Viền DÀY nâu đen (~8 px ở cỡ ô) quanh vật và các khối chính → còn ~1 px sau khi thu nhỏ.
2. Mỗi chất liệu đúng 3 tông phẳng (sáng / vừa / tối), sáng từ trên trái; KHÔNG gradient, nhiễu, bóng kiểu ảnh chụp.
3. Tương phản độ sáng giữa mái / tường / cửa (cửa tối trên tường sáng hoặc ngược lại) để nhìn nhỏ vẫn đọc được.
4. Chi tiết TO và ÍT: không nét nào mảnh hơn ~6 px, gộp hoa văn lặp thành vài mảng lớn, tối đa ~5 cửa sổ mỗi hàng.
5. Dáng hình riêng, nhận ra ngay khi chỉ còn bóng đen; tối đa ~12 màu mỗi vật.
6. Địa danh thật: giữ đặc điểm nhận diện nhưng PHÓNG TO chúng, bỏ chi tiết vụn.

Hậu kỳ bổ sung trong build_province.polish(): bù tương phản / độ bão hoà, 24 màu, viền trong 1 px màu mực.
"""

STYLE = (
    "charming polished 2D game art in the same look as the reference. IMPORTANT, this art will be shown very small"
    " in the game (each object only about 40 to 90 pixels wide), so design it for that size:"
    " a THICK dark brown outline (about 8 px) around the object and around its main parts;"
    " flat colors only, every material in exactly three flat tones (light side lit from the upper left, mid tone,"
    " shade side), no gradients, no texture noise, no photo-like shading;"
    " strong light/dark value contrast between roof, walls and openings so it still reads when tiny;"
    " bold simple shapes with a unique, instantly readable silhouette;"
    " keep every detail BIG and FEW: no line thinner than about 6 px, merge repeated small patterns into a few large"
    " ones, at most about five windows per row, enlarge the signature features and leave out small clutter;"
    " about 12 colors per object at most"
)
