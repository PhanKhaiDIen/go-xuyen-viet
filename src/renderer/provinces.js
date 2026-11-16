// Làng Gõ - 63 tỉnh thành (địa giới trước sáp nhập 7/2025) cho hành trình tàu xuyên Việt.
// [id, tên, vùng, vĩ độ, kinh độ tỉnh lỵ (gần đúng), địa danh nổi bật]
(function () {
  const REGIONS = {
    db: 'Đông Bắc',
    tb: 'Tây Bắc',
    dbsh: 'Đồng bằng sông Hồng',
    btb: 'Bắc Trung Bộ',
    ntb: 'Duyên hải Nam Trung Bộ',
    tn: 'Tây Nguyên',
    dnb: 'Đông Nam Bộ',
    tnb: 'Đồng bằng sông Cửu Long',
  };

  const ROWS = [
    ['ha-giang', 'Hà Giang', 'db', 22.82, 104.98, 'Cột cờ Lũng Cú'],
    ['cao-bang', 'Cao Bằng', 'db', 22.67, 106.26, 'Thác Bản Giốc'],
    ['lao-cai', 'Lào Cai', 'db', 22.48, 103.97, 'Ruộng bậc thang Sa Pa'],
    ['bac-kan', 'Bắc Kạn', 'db', 22.15, 105.83, 'Hồ Ba Bể'],
    ['lang-son', 'Lạng Sơn', 'db', 21.85, 106.76, 'Động Tam Thanh'],
    ['tuyen-quang', 'Tuyên Quang', 'db', 21.82, 105.21, 'Cây đa Tân Trào'],
    ['yen-bai', 'Yên Bái', 'db', 21.72, 104.9, 'Ruộng bậc thang Mù Cang Chải'],
    ['thai-nguyen', 'Thái Nguyên', 'db', 21.59, 105.85, 'Đồi chè Tân Cương'],
    ['phu-tho', 'Phú Thọ', 'db', 21.32, 105.4, 'Đền Hùng'],
    ['bac-giang', 'Bắc Giang', 'db', 21.27, 106.19, 'Vải thiều Lục Ngạn'],
    ['quang-ninh', 'Quảng Ninh', 'db', 20.95, 107.08, 'Vịnh Hạ Long'],
    ['lai-chau', 'Lai Châu', 'tb', 22.4, 103.46, 'Đèo Ô Quy Hồ'],
    ['dien-bien', 'Điện Biên', 'tb', 21.39, 103.02, 'Đồi A1'],
    ['son-la', 'Sơn La', 'tb', 21.33, 103.91, 'Đồi chè Mộc Châu'],
    ['hoa-binh', 'Hòa Bình', 'tb', 20.82, 105.34, 'Bản Lác Mai Châu'],
    ['vinh-phuc', 'Vĩnh Phúc', 'dbsh', 21.31, 105.6, 'Tam Đảo'],
    ['bac-ninh', 'Bắc Ninh', 'dbsh', 21.19, 106.08, 'Quan họ Kinh Bắc'],
    ['ha-noi', 'Hà Nội', 'dbsh', 21.03, 105.85, 'Hồ Gươm và phố cổ'],
    ['hai-duong', 'Hải Dương', 'dbsh', 20.94, 106.33, 'Côn Sơn – Kiếp Bạc'],
    ['hai-phong', 'Hải Phòng', 'dbsh', 20.86, 106.68, 'Đảo Cát Bà'],
    ['hung-yen', 'Hưng Yên', 'dbsh', 20.65, 106.05, 'Phố Hiến'],
    ['ha-nam', 'Hà Nam', 'dbsh', 20.54, 105.92, 'Chùa Tam Chúc'],
    ['thai-binh', 'Thái Bình', 'dbsh', 20.45, 106.34, 'Chùa Keo'],
    ['nam-dinh', 'Nam Định', 'dbsh', 20.42, 106.17, 'Đền Trần'],
    ['ninh-binh', 'Ninh Bình', 'dbsh', 20.25, 105.97, 'Tràng An'],
    ['thanh-hoa', 'Thanh Hóa', 'btb', 19.81, 105.78, 'Thành nhà Hồ'],
    ['nghe-an', 'Nghệ An', 'btb', 18.68, 105.68, 'Làng Sen'],
    ['ha-tinh', 'Hà Tĩnh', 'btb', 18.34, 105.91, 'Biển Thiên Cầm'],
    ['quang-binh', 'Quảng Bình', 'btb', 17.47, 106.62, 'Động Phong Nha'],
    ['quang-tri', 'Quảng Trị', 'btb', 16.82, 107.1, 'Thành cổ Quảng Trị'],
    ['hue', 'Thừa Thiên Huế', 'btb', 16.46, 107.59, 'Đại Nội Huế'],
    ['da-nang', 'Đà Nẵng', 'ntb', 16.05, 108.2, 'Cầu Rồng'],
    ['quang-nam', 'Quảng Nam', 'ntb', 15.57, 108.47, 'Phố cổ Hội An'],
    ['quang-ngai', 'Quảng Ngãi', 'ntb', 15.12, 108.8, 'Đảo Lý Sơn'],
    ['binh-dinh', 'Bình Định', 'ntb', 13.78, 109.22, 'Tháp Đôi'],
    ['phu-yen', 'Phú Yên', 'ntb', 13.09, 109.3, 'Gành Đá Đĩa'],
    ['khanh-hoa', 'Khánh Hòa', 'ntb', 12.24, 109.19, 'Biển Nha Trang'],
    ['ninh-thuan', 'Ninh Thuận', 'ntb', 11.57, 108.99, 'Tháp Po Klong Garai'],
    ['binh-thuan', 'Bình Thuận', 'ntb', 10.93, 108.1, 'Đồi cát Mũi Né'],
    ['kon-tum', 'Kon Tum', 'tn', 14.35, 108.0, 'Nhà rông Kon Klor'],
    ['gia-lai', 'Gia Lai', 'tn', 13.98, 108.0, 'Biển Hồ Pleiku'],
    ['dak-lak', 'Đắk Lắk', 'tn', 12.67, 108.04, 'Cà phê Buôn Ma Thuột'],
    ['dak-nong', 'Đắk Nông', 'tn', 12.0, 107.69, 'Thác Dray Sáp'],
    ['lam-dong', 'Lâm Đồng', 'tn', 11.94, 108.44, 'Đà Lạt ngàn hoa'],
    ['binh-phuoc', 'Bình Phước', 'dnb', 11.53, 106.89, 'Vườn điều'],
    ['tay-ninh', 'Tây Ninh', 'dnb', 11.31, 106.1, 'Núi Bà Đen'],
    ['binh-duong', 'Bình Dương', 'dnb', 10.98, 106.65, 'Gốm Lái Thiêu'],
    ['dong-nai', 'Đồng Nai', 'dnb', 10.95, 106.82, 'Rừng Nam Cát Tiên'],
    ['tp-hcm', 'TP. Hồ Chí Minh', 'dnb', 10.78, 106.7, 'Chợ Bến Thành'],
    ['ba-ria-vung-tau', 'Bà Rịa – Vũng Tàu', 'dnb', 10.35, 107.08, 'Biển Vũng Tàu'],
    ['long-an', 'Long An', 'tnb', 10.54, 106.41, 'Làng nổi Tân Lập'],
    ['dong-thap', 'Đồng Tháp', 'tnb', 10.46, 105.63, 'Đồng sen Tháp Mười'],
    ['an-giang', 'An Giang', 'tnb', 10.39, 105.44, 'Rừng tràm Trà Sư'],
    ['tien-giang', 'Tiền Giang', 'tnb', 10.36, 106.36, 'Chợ nổi Cái Bè'],
    ['vinh-long', 'Vĩnh Long', 'tnb', 10.25, 105.97, 'Cù lao An Bình'],
    ['ben-tre', 'Bến Tre', 'tnb', 10.24, 106.38, 'Xứ dừa'],
    ['can-tho', 'Cần Thơ', 'tnb', 10.03, 105.78, 'Chợ nổi Cái Răng'],
    ['kien-giang', 'Kiên Giang', 'tnb', 10.01, 105.08, 'Đảo Phú Quốc'],
    ['tra-vinh', 'Trà Vinh', 'tnb', 9.93, 106.34, 'Ao Bà Om'],
    ['hau-giang', 'Hậu Giang', 'tnb', 9.78, 105.47, 'Chợ nổi Ngã Bảy'],
    ['soc-trang', 'Sóc Trăng', 'tnb', 9.6, 105.97, 'Chùa Dơi'],
    ['bac-lieu', 'Bạc Liêu', 'tnb', 9.29, 105.72, 'Cánh đồng điện gió'],
    ['ca-mau', 'Cà Mau', 'tnb', 9.18, 105.15, 'Mũi Cà Mau'],
  ];

  const LIST = ROWS.map(([id, name, region, lat, lon, mark], i) => ({ id, name, region, lat, lon, mark, order: i }));
  const BY_ID = Object.fromEntries(LIST.map((p) => [p.id, p]));

  // khoảng cách đường chim bay (km)
  function distKm(a, b) {
    const R = 6371, rad = Math.PI / 180;
    const dLat = (b.lat - a.lat) * rad, dLon = (b.lon - a.lon) * rad;
    const h = Math.sin(dLat / 2) ** 2 + Math.cos(a.lat * rad) * Math.cos(b.lat * rad) * Math.sin(dLon / 2) ** 2;
    return Math.round(2 * R * Math.asin(Math.sqrt(h)));
  }

  // n ga gần nhất chưa đi
  function nextStations(curId, visited, n = 3) {
    const cur = BY_ID[curId];
    const seen = new Set(visited);
    return LIST.filter((p) => !seen.has(p.id))
      .map((p) => ({ p, km: cur ? distKm(cur, p) : 0 }))
      .sort((a, b) => a.km - b.km)
      .slice(0, n);
  }

  window.PROVINCES = { REGIONS, LIST, BY_ID, distKm, nextStations };
})();
