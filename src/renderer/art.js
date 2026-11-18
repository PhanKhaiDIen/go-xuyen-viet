// Làng Gõ - hình vẽ của làng: ưu tiên sprite trong sprites.png, thiếu thì vẽ bằng code
(function () {
  function R(ctx, x, y, w, h, c) {
    ctx.fillStyle = c;
    ctx.fillRect(Math.round(x), Math.round(y), w, h);
  }
  function blob(ctx, cx, cy, r, c) {
    for (let dy = -r; dy <= r; dy++) {
      const w = Math.floor(Math.sqrt(r * r - dy * dy));
      R(ctx, cx - w, cy + dy, 2 * w + 1, 1, c);
    }
  }
  function ring(ctx, cx, cy, r, c) {
    for (let a = 0; a < 24; a++) {
      const t = (a / 24) * Math.PI * 2;
      R(ctx, cx + Math.round(Math.cos(t) * r), cy + Math.round(Math.sin(t) * r), 1, 1, c);
    }
  }
  const winColor = (env) => (env.night ? '#ffd866' : '#8ec5e8');

  // ---------------- SPRITE (ảnh vẽ sẵn, gấp đôi độ phân giải logic) ----------------
  // sprites.js khai báo window.SPRITES = { img, frames: { key: [x, y, w, h] } }.
  // Chưa có ảnh hoặc ảnh chưa tải xong thì vẽ bằng code như cũ.
  const ATLAS = window.SPRITES || null;
  let atlasImg = null;
  if (ATLAS) { atlasImg = new Image(); atlasImg.src = ATLAS.img; }
  const frameOf = (key) => (ATLAS && ATLAS.frames[key]) || null;
  // vẽ sprite với tâm đáy tại (cx, gy); dir < 0 thì lật ngang
  function spr(ctx, key, cx, gy, dir) {
    const f = frameOf(key);
    if (!f || !atlasImg.complete || !atlasImg.naturalWidth) return false;
    const [sx, sy, sw, sh, ax] = f;
    const w = sw / 2, h = sh / 2;
    // ax: điểm neo ngang (px ảnh); mặc định giữa ảnh. Lật ngang thì lật quanh điểm neo
    const a = ax == null ? sw / 2 : ax;
    const x0 = Math.round(cx - (dir < 0 ? sw - a : a) / 2), y0 = Math.round(gy - h);
    if (dir < 0) {
      ctx.save(); ctx.translate(x0 + w, y0); ctx.scale(-1, 1);
      ctx.drawImage(atlasImg, sx, sy, sw, sh, 0, 0, w, h);
      ctx.restore();
    } else ctx.drawImage(atlasImg, sx, sy, sw, sh, x0, y0, w, h);
    return true;
  }

  // ---------------- CÔNG TRÌNH ----------------
  const BUILDINGS = {
    nhatranh: {
      name: 'Nhà tranh',
      h: () => 21,
      draw(ctx, cx, gy, lvl, env) {
        R(ctx, cx - 10, gy - 12, 20, 12, '#e6c48a');
        R(ctx, cx + 8, gy - 12, 2, 12, '#cfa96e');
        R(ctx, cx - 2, gy - 7, 4, 7, '#7a4b2a');
        R(ctx, cx - 8, gy - 9, 3, 3, winColor(env));
        R(ctx, cx + 4, gy - 9, 3, 3, winColor(env));
        for (let k = 0; k < 8; k++) {
          const w = 26 - k * 3;
          R(ctx, cx - w / 2, gy - 13 - k, w, 1, k % 2 ? '#b8903a' : '#c9a043');
        }
      },
    },
    nhangoi: {
      name: 'Nhà ngói',
      h: (lvl) => 11 * lvl + 7,
      ownLevels: true,
      draw(ctx, cx, gy, lvl, env) {
        for (let f = 0; f < lvl; f++) {
          const y = gy - 11 * (f + 1);
          R(ctx, cx - 11, y, 22, 11, '#f1dfbd');
          R(ctx, cx + 9, y, 2, 11, '#dcc8a2');
          R(ctx, cx - 11, y, 22, 1, '#d8c39c');
          R(ctx, cx - 8, y + 3, 4, 4, winColor(env));
          R(ctx, cx + 4, y + 3, 4, 4, winColor(env));
          if (f > 0) R(ctx, cx - 12, y + 10, 24, 1, '#9b7653');
        }
        R(ctx, cx - 2, gy - 7, 4, 7, '#8a4b2a');
        const top = gy - 11 * lvl;
        for (let k = 0; k < 7; k++) {
          const w = Math.round(27 - k * 3.6);
          R(ctx, cx - w / 2, top - 1 - k, w, 1, k % 2 ? '#a83a26' : '#c4442c');
        }
      },
    },
    gieng: {
      name: 'Giếng nước',
      h: () => 16,
      draw(ctx, cx, gy) {
        R(ctx, cx - 7, gy - 5, 14, 5, '#9aa0a6');
        R(ctx, cx - 7, gy - 3, 14, 1, '#7d8389');
        R(ctx, cx - 3, gy - 5, 1, 2, '#7d8389');
        R(ctx, cx + 3, gy - 2, 1, 2, '#7d8389');
        R(ctx, cx - 6, gy - 6, 12, 1, '#3b7dd8');
        R(ctx, cx - 7, gy - 14, 1, 9, '#6b4426');
        R(ctx, cx + 6, gy - 14, 1, 9, '#6b4426');
        R(ctx, cx - 9, gy - 15, 18, 2, '#a83a26');
        R(ctx, cx - 7, gy - 16, 14, 1, '#c4442c');
        R(ctx, cx, gy - 13, 1, 4, '#d9c08a');
        R(ctx, cx - 1, gy - 10, 3, 2, '#6b4426');
      },
    },
    cayda: {
      name: 'Cây đa',
      h: () => 31,
      draw(ctx, cx, gy) {
        R(ctx, cx - 2, gy - 13, 4, 13, '#6b4426');
        R(ctx, cx - 6, gy - 11, 1, 11, '#7a5232');
        R(ctx, cx + 5, gy - 10, 1, 10, '#7a5232');
        R(ctx, cx - 3, gy - 1, 6, 1, '#5a381f');
        blob(ctx, cx, gy - 21, 10, '#2f8f46');
        blob(ctx, cx - 8, gy - 17, 6, '#2f8f46');
        blob(ctx, cx + 8, gy - 17, 6, '#2f8f46');
        blob(ctx, cx - 3, gy - 24, 4, '#43b05c');
        blob(ctx, cx + 5, gy - 20, 3, '#43b05c');
      },
    },
    caphe: {
      name: 'Quán cà phê',
      h: () => 23,
      draw(ctx, cx, gy, lvl, env) {
        R(ctx, cx - 12, gy - 14, 24, 14, '#7b5a43');
        R(ctx, cx + 10, gy - 14, 2, 14, '#6a4c38');
        R(ctx, cx - 9, gy - 10, 9, 6, winColor(env));
        R(ctx, cx - 5, gy - 10, 1, 6, '#5a4030');
        R(ctx, cx + 3, gy - 9, 5, 9, '#3e2a1e');
        for (let i = 0; i < 13; i++) R(ctx, cx - 13 + i * 2, gy - 17, 2, 3, i % 2 ? '#ffffff' : '#d64541');
        R(ctx, cx - 12, gy - 20, 24, 3, '#4a3428');
        R(ctx, cx - 6, gy - 23, 12, 3, '#f5d76e');
        R(ctx, cx - 4, gy - 22, 1, 1, '#4a3428');
        R(ctx, cx - 2, gy - 22, 1, 1, '#4a3428');
        R(ctx, cx + 1, gy - 22, 3, 1, '#4a3428');
        R(ctx, cx + 13, gy - 4, 5, 1, '#6b4426');
        R(ctx, cx + 15, gy - 3, 1, 3, '#6b4426');
        R(ctx, cx + 14, gy - 6, 2, 2, '#ffffff');
      },
    },
    banhmi: {
      name: 'Xe bánh mì',
      h: () => 21,
      draw(ctx, cx, gy) {
        R(ctx, cx - 11, gy - 21, 22, 2, '#e74c3c');
        R(ctx, cx - 9, gy - 22, 18, 1, '#ff6b5b');
        R(ctx, cx + 9, gy - 19, 1, 7, '#666');
        R(ctx, cx - 9, gy - 17, 18, 5, '#cfeaff');
        R(ctx, cx - 9, gy - 17, 18, 1, '#9fb8c9');
        R(ctx, cx - 7, gy - 14, 4, 2, '#e1a95f');
        R(ctx, cx - 2, gy - 14, 4, 2, '#d4974a');
        R(ctx, cx + 3, gy - 14, 4, 2, '#e1a95f');
        R(ctx, cx - 10, gy - 12, 20, 9, '#2e86de');
        R(ctx, cx - 8, gy - 11, 16, 3, '#f9e79f');
        R(ctx, cx - 6, gy - 10, 2, 1, '#c0392b');
        R(ctx, cx - 3, gy - 10, 5, 1, '#c0392b');
        R(ctx, cx + 3, gy - 10, 3, 1, '#c0392b');
        blob(ctx, cx - 6, gy - 2, 2, '#333');
        blob(ctx, cx + 6, gy - 2, 2, '#333');
      },
    },
    vanphong: {
      name: 'Văn phòng',
      h: () => 36,
      draw(ctx, cx, gy, lvl, env) {
        R(ctx, cx - 11, gy - 32, 22, 32, '#8fa3b8');
        R(ctx, cx + 9, gy - 32, 2, 32, '#7a8ea3');
        for (let r = 0; r < 4; r++)
          for (let c = 0; c < 3; c++) {
            const lit = env.night ? (r * 3 + c + env.seed) % 3 !== 0 : true;
            R(ctx, cx - 8 + c * 6, gy - 29 + r * 6, 4, 3, lit ? winColor(env) : '#4b5b6b');
          }
        R(ctx, cx - 3, gy - 6, 6, 6, '#34495e');
        R(ctx, cx - 12, gy - 33, 24, 2, '#5d6d7e');
        R(ctx, cx + 5, gy - 36, 1, 3, '#555');
        R(ctx, cx + 4, gy - 37, 3, 1, env.blink ? '#ff4d4d' : '#992222');
      },
    },
    chua: {
      name: 'Chùa',
      h: () => 37,
      draw(ctx, cx, gy) {
        R(ctx, cx - 12, gy - 3, 24, 3, '#a0a0a0');
        R(ctx, cx - 9, gy - 12, 18, 9, '#b33939');
        R(ctx, cx - 7, gy - 12, 1, 9, '#f1c40f');
        R(ctx, cx + 6, gy - 12, 1, 9, '#f1c40f');
        R(ctx, cx - 2, gy - 9, 4, 6, '#5a1e1e');
        const roof = (y, w) => {
          R(ctx, cx - w / 2, y, w, 2, '#2d3436');
          R(ctx, cx - w / 2 - 1, y - 1, 2, 1, '#2d3436');
          R(ctx, cx + w / 2 - 1, y - 1, 2, 1, '#2d3436');
          R(ctx, cx - w / 2, y + 2, w, 1, '#f1c40f');
        };
        roof(gy - 15, 26);
        R(ctx, cx - 7, gy - 21, 14, 6, '#b33939');
        roof(gy - 24, 20);
        R(ctx, cx - 5, gy - 29, 10, 5, '#b33939');
        roof(gy - 32, 14);
        R(ctx, cx - 1, gy - 37, 2, 5, '#f1c40f');
      },
    },
    thap: {
      name: 'Tháp đồng hồ',
      h: () => 48,
      draw(ctx, cx, gy, lvl, env) {
        R(ctx, cx - 6, gy - 38, 12, 38, '#efe1c6');
        R(ctx, cx + 4, gy - 38, 2, 38, '#d8c7a8');
        R(ctx, cx - 7, gy - 26, 14, 1, '#b9a27c');
        R(ctx, cx - 7, gy - 14, 14, 1, '#b9a27c');
        R(ctx, cx - 2, gy - 6, 4, 6, '#6b4426');
        R(ctx, cx - 2, gy - 20, 4, 3, winColor(env));
        blob(ctx, cx, gy - 32, 4, '#ffffff');
        ring(ctx, cx, gy - 32, 4, '#5a4a3a');
        const d = env.date || new Date();
        const ha = ((d.getHours() % 12) / 12) * Math.PI * 2 - Math.PI / 2;
        const ma = (d.getMinutes() / 60) * Math.PI * 2 - Math.PI / 2;
        for (let i = 1; i <= 2; i++) R(ctx, cx + Math.round(Math.cos(ha) * i), gy - 32 + Math.round(Math.sin(ha) * i), 1, 1, '#222');
        for (let i = 1; i <= 3; i++) R(ctx, cx + Math.round(Math.cos(ma) * i), gy - 32 + Math.round(Math.sin(ma) * i), 1, 1, '#c0392b');
        for (let k = 0; k < 9; k++) {
          const w = Math.max(2, Math.round(16 - k * 1.8));
          R(ctx, cx - w / 2, gy - 39 - k, w, 1, k % 2 ? '#17594a' : '#1e6f5c');
        }
        R(ctx, cx, gy - 49, 1, 2, '#f1c40f');
      },
    },
  };

  const BKEY = { nhangoi: (l) => 'nhangoi' + Math.max(1, Math.min(3, l)) };
  for (const [id, def] of Object.entries(BUILDINGS)) {
    const key = (l) => (BKEY[id] ? BKEY[id](l) : id);
    const draw0 = def.draw, h0 = def.h;
    def.draw = function (ctx, cx, gy, lvl, env) {
      if (!spr(ctx, key(lvl), cx, gy, 1)) draw0.call(this, ctx, cx, gy, lvl, env);
    };
    def.h = (l) => { const f = frameOf(key(l)); return f ? Math.round(f[3] / 2) : h0(l); };
  }

  function drawLevelMarks(ctx, def, cx, gy, lvl, t) {
    if (def.ownLevels || lvl < 2) return;
    const top = gy - def.h(lvl);
    R(ctx, cx - 9, top - 6, 1, 7, '#555');
    const wave = Math.floor(t * 4) % 2;
    R(ctx, cx - 8, top - 6, 4, 2, '#e74c3c');
    R(ctx, cx - 8 + 1, top - 4 + wave * 0, 3, 1, '#c0392b');
    if (lvl >= 3) {
      R(ctx, cx + 7, top - 6, 1, 1, '#ffd84a');
      R(ctx, cx + 6, top - 5, 3, 1, '#ffd84a');
      R(ctx, cx + 7, top - 4, 1, 1, '#ffd84a');
    }
  }

  // ---------------- CƯ DÂN ----------------
  const HATS = {
    nonla(ctx, x, y) {
      R(ctx, x - 4, y - 1, 8, 1, '#e8d18f');
      R(ctx, x - 3, y - 2, 6, 1, '#e8d18f');
      R(ctx, x - 2, y - 3, 4, 1, '#d9bf74');
      R(ctx, x - 1, y - 4, 2, 1, '#d9bf74');
    },
    noncoi(ctx, x, y) {
      R(ctx, x - 3, y - 1, 7, 1, '#5b6b3a');
      R(ctx, x - 2, y - 3, 5, 2, '#6b7d45');
    },
    mubaohiem(ctx, x, y) {
      R(ctx, x - 3, y - 1, 7, 1, '#c0392b');
      R(ctx, x - 2, y - 3, 5, 2, '#e74c3c');
      R(ctx, x - 1, y - 3, 1, 1, '#ff9b8f');
    },
    vuongmien(ctx, x, y) {
      R(ctx, x - 2, y - 2, 5, 2, '#f1c40f');
      R(ctx, x - 2, y - 3, 1, 1, '#f1c40f');
      R(ctx, x, y - 3, 1, 1, '#f1c40f');
      R(ctx, x + 2, y - 3, 1, 1, '#f1c40f');
      R(ctx, x, y - 2, 1, 1, '#e74c3c');
    },
  };

  // cư dân bằng sprite: mỗi màu áo có bộ khung riêng (vil_<tư thế>_<màu>)
  function drawVillagerSprite(ctx, v, gy, t) {
    const meta = ATLAS && ATLAS.vil;
    if (!meta) return false;
    const col = String(v.shirt || '').replace('#', '').toLowerCase();
    let pose = 'idle', y = gy;
    if (v.state === 'walk') pose = Math.floor(t * 8 + v.phase) % 2 ? 'walk1' : 'walk2';
    else if (v.state === 'cheer') { pose = 'cheer'; y -= Math.round(Math.abs(Math.sin(t * 9 + v.phase)) * 3); }
    else if (v.state === 'work') pose = Math.floor(t * (v.swing || 6) + v.phase) % 2 === 0 ? 'work1' : 'work2';
    else if (v.state === 'sleep') pose = 'sleep';
    const key = frameOf(`vil_${pose}_${col}`) ? `vil_${pose}_${col}` : `vil_${pose}_3498db`;
    if (!spr(ctx, key, v.x, y, v.dir)) return false;
    if (v.hat && frameOf('hat_' + v.hat)) {
      const hd = pose === 'sleep' ? meta.sleep : meta.stand;
      const sink = meta.hats[v.hat] * hd.h;
      spr(ctx, 'hat_' + v.hat, v.x + hd.dx * (v.dir < 0 ? -1 : 1), y - hd.top + sink, 1);
    }
    return true;
  }

  // v: {x, dir, shirt, hair, hat, state, t0}
  function drawVillager(ctx, v, gy, t) {
    if (drawVillagerSprite(ctx, v, gy, t)) return;
    const x = Math.round(v.x);
    const skin = v.skin || '#f2c8a0';
    const pants = '#3d4b63';
    const moving = v.state === 'walk';
    const f = moving ? Math.floor(t * 8 + v.phase) % 2 : 0;
    let y = gy;
    if (v.state === 'cheer') y -= Math.round(Math.abs(Math.sin(t * 9 + v.phase)) * 3);
    if (v.state === 'sleep') {
      R(ctx, x - 3, y - 2, 6, 2, pants);
      R(ctx, x - 2, y - 5, 4, 3, v.shirt);
      R(ctx, x - 2, y - 9, 4, 4, skin);
      R(ctx, x - 2, y - 9, 4, 1, v.hair);
      R(ctx, x - 1, y - 7, 1, 1, '#555');
      R(ctx, x + 1, y - 7, 1, 1, '#555');
      if (v.hat && HATS[v.hat]) HATS[v.hat](ctx, x, y - 9);
      return;
    }
    // chân
    R(ctx, x - 2 + (f ? -1 : 0), y - 3, 1, 3, pants);
    R(ctx, x + 1 + (f ? 1 : 0), y - 3, 1, 3, pants);
    // áo + tay
    R(ctx, x - 2, y - 6, 4, 3, v.shirt);
    if (v.state === 'cheer') {
      R(ctx, x - 3, y - 9, 1, 3, skin);
      R(ctx, x + 2, y - 9, 1, 3, skin);
    } else {
      R(ctx, x - 3, y - 6, 1, 2, skin);
      R(ctx, x + 2, y - 6, 1, 2, skin);
    }
    // đầu
    R(ctx, x - 2, y - 10, 4, 4, skin);
    R(ctx, x - 2, y - 10, 4, 1, v.hair);
    R(ctx, v.dir > 0 ? x - 2 : x + 1, y - 9, 1, 2, v.hair);
    R(ctx, v.dir > 0 ? x + 1 : x - 2, y - 8, 1, 1, '#222');
    if (v.hat && HATS[v.hat]) HATS[v.hat](ctx, x, y - 10);
    // búa khi làm việc
    if (v.state === 'work') {
      const up = Math.floor(t * (v.swing || 6) + v.phase) % 2 === 0;
      const hx = x + v.dir * 3;
      if (up) {
        R(ctx, hx, y - 10, 1, 4, '#7a4b2a');
        R(ctx, hx - 1, y - 11, 3, 1, '#9aa0a6');
      } else {
        R(ctx, v.dir > 0 ? hx : hx - 2, y - 6, 3, 1, '#7a4b2a');
        R(ctx, v.dir > 0 ? hx + 3 : hx - 3, y - 7, 1, 3, '#9aa0a6');
      }
    }
  }

  // ---------------- THÚ NUÔI ----------------
  const PETS = {
    ga(ctx, x, gy, dir, t) {
      const peck = Math.floor(t * 3) % 4 === 0;
      R(ctx, x - 2, gy - 5, 4, 3, '#fafafa');
      R(ctx, x - dir * 3, gy - 6, 1, 2, '#2c3e50');
      const hx = x + dir * 2;
      R(ctx, hx - (dir < 0 ? 1 : 0), gy - (peck ? 4 : 7), 2, 2, '#fafafa');
      R(ctx, hx, gy - (peck ? 5 : 8), 1, 1, '#e74c3c');
      R(ctx, hx + dir * 1 + (dir < 0 ? -1 : 1) * 0, gy - (peck ? 3 : 6), 1, 1, '#f39c12');
      R(ctx, x - 1, gy - 2, 1, 2, '#f39c12');
      R(ctx, x + 1, gy - 2, 1, 2, '#f39c12');
    },
    meo(ctx, x, gy, dir, t) {
      R(ctx, x - 3, gy - 4, 6, 2, '#e67e22');
      R(ctx, x - 2, gy - 4, 1, 2, '#c0611a');
      R(ctx, x, gy - 4, 1, 2, '#c0611a');
      const hx = x + dir * 3;
      R(ctx, hx - 1, gy - 6, 3, 3, '#e67e22');
      R(ctx, hx - 1, gy - 7, 1, 1, '#e67e22');
      R(ctx, hx + 1, gy - 7, 1, 1, '#e67e22');
      R(ctx, hx + (dir > 0 ? 1 : -1), gy - 5, 1, 1, '#222');
      const tail = Math.floor(t * 2) % 2;
      R(ctx, x - dir * 4, gy - 5 - tail, 1, 2, '#e67e22');
      R(ctx, x - 3, gy - 2, 1, 2, '#e67e22');
      R(ctx, x + 2, gy - 2, 1, 2, '#e67e22');
    },
    trau(ctx, x, gy, dir) {
      R(ctx, x - 5, gy - 7, 10, 4, '#4b4f54');
      R(ctx, x - 4, gy - 3, 1, 3, '#3a3d41');
      R(ctx, x - 2, gy - 3, 1, 3, '#3a3d41');
      R(ctx, x + 2, gy - 3, 1, 3, '#3a3d41');
      R(ctx, x + 4, gy - 3, 1, 3, '#3a3d41');
      const hx = x + dir * 6;
      R(ctx, hx - 1, gy - 8, 3, 3, '#4b4f54');
      R(ctx, hx - 2, gy - 9, 1, 1, '#e8e0cc');
      R(ctx, hx + 2, gy - 9, 1, 1, '#e8e0cc');
      R(ctx, hx - 3, gy - 10, 1, 1, '#e8e0cc');
      R(ctx, hx + 3, gy - 10, 1, 1, '#e8e0cc');
      R(ctx, x - dir * 6, gy - 7, 1, 3, '#3a3d41');
    },
    lan(ctx, x, gy, dir, t) {
      const b = Math.round(Math.abs(Math.sin(t * 6)) * 2);
      for (let i = 0; i < 4; i++) R(ctx, x - dir * (3 + i * 2) - (dir < 0 ? 1 : 0), gy - 6 + (i % 2), 3, 3, i % 2 ? '#f1c40f' : '#e74c3c');
      R(ctx, x - dir * 4, gy - 3, 1, 3, '#333');
      R(ctx, x - dir * 9, gy - 3, 1, 3, '#333');
      const hx = x + dir * 1;
      R(ctx, hx - 3, gy - 10 - b, 7, 6, '#e74c3c');
      R(ctx, hx - 3, gy - 11 - b, 7, 1, '#f1c40f');
      R(ctx, hx - 1, gy - 12 - b, 3, 1, '#ffffff');
      R(ctx, hx + (dir > 0 ? 1 : -2), gy - 9 - b, 2, 2, '#ffffff');
      R(ctx, hx + (dir > 0 ? 2 : -2), gy - 9 - b, 1, 1, '#222');
      R(ctx, hx - 3, gy - 5 - b, 7, 1, '#f1c40f');
      R(ctx, hx, gy - 4, 1, 4, '#333');
    },
  };

  const BOB = { ga: 8, meo: 7, lan: 6 };
  for (const id of Object.keys(PETS)) {
    const draw0 = PETS[id];
    PETS[id] = function (ctx, x, gy, dir, t) {
      const bob = BOB[id] ? Math.floor(t * BOB[id]) % 2 : 0;
      if (!spr(ctx, id, x, gy - bob, dir)) draw0(ctx, x, gy, dir, t);
    };
  }

  // ---------------- TRANG TRÍ ----------------
  const DECOR = {
    denlong(ctx, x, gy, t, env) {
      R(ctx, x, gy - 15, 1, 15, '#6b4426');
      R(ctx, x, gy - 15, 5, 1, '#6b4426');
      if (env.night) blob(ctx, x + 4, gy - 11, 4, 'rgba(255,120,80,0.25)');
      R(ctx, x + 3, gy - 13, 3, 5, '#e74c3c');
      R(ctx, x + 3, gy - 14, 3, 1, '#f1c40f');
      R(ctx, x + 3, gy - 8, 3, 1, '#f1c40f');
      R(ctx, x + 4, gy - 7, 1, 2, '#f1c40f');
    },
    chauhoa(ctx, x, gy) {
      R(ctx, x - 2, gy - 3, 5, 3, '#c0703a');
      R(ctx, x - 3, gy - 4, 7, 1, '#a65d2e');
      R(ctx, x, gy - 7, 1, 3, '#2f8f46');
      R(ctx, x - 2, gy - 7, 1, 2, '#2f8f46');
      R(ctx, x + 2, gy - 6, 1, 2, '#2f8f46');
      R(ctx, x, gy - 8, 1, 1, '#ff6fa8');
      R(ctx, x - 2, gy - 8, 1, 1, '#ffd84a');
      R(ctx, x + 2, gy - 7, 1, 1, '#ff6fa8');
    },
    ghenda(ctx, x, gy) {
      R(ctx, x - 4, gy - 3, 9, 1, '#a9afb5');
      R(ctx, x - 4, gy - 2, 9, 1, '#8a9096');
      R(ctx, x - 3, gy - 1, 1, 1, '#7d8389');
      R(ctx, x + 3, gy - 1, 1, 1, '#7d8389');
    },
    butre(ctx, x, gy, t) {
      const sway = Math.round(Math.sin(t * 1.5) * 0.6);
      [[-3, 16], [-1, 19], [1, 17], [3, 14]].forEach(([dx, h]) => {
        R(ctx, x + dx, gy - h, 1, h, '#6fae3c');
        R(ctx, x + dx + sway, gy - h - 1, 1, 1, '#6fae3c');
        R(ctx, x + dx - 1, gy - h + 4, 1, 1, '#3f8f2f');
        R(ctx, x + dx + 1, gy - h + 8, 1, 1, '#3f8f2f');
      });
    },
    hangrao(ctx, x, gy) {
      for (let i = 0; i < 5; i++) R(ctx, x - 7 + i * 3, gy - 6, 1, 6, '#a0703f');
      R(ctx, x - 8, gy - 5, 15, 1, '#8a5c30');
      R(ctx, x - 8, gy - 2, 15, 1, '#8a5c30');
    },
    caymai(ctx, x, gy) {
      R(ctx, x, gy - 10, 1, 10, '#5a381f');
      R(ctx, x - 3, gy - 8, 3, 1, '#5a381f');
      R(ctx, x + 1, gy - 11, 3, 1, '#5a381f');
      [[-4, -9], [-2, -11], [0, -13], [2, -12], [4, -10], [-1, -8], [3, -8], [1, -15], [-3, -13]].forEach(([dx, dy]) =>
        R(ctx, x + dx, gy + dy, 2, 2, '#ffd23f')
      );
    },
    caydao(ctx, x, gy) {
      R(ctx, x, gy - 10, 1, 10, '#5a381f');
      R(ctx, x - 3, gy - 9, 3, 1, '#5a381f');
      R(ctx, x + 1, gy - 12, 3, 1, '#5a381f');
      [[-4, -10], [-2, -12], [0, -14], [2, -13], [4, -11], [-1, -9], [3, -9], [1, -16], [-3, -14]].forEach(([dx, dy]) =>
        R(ctx, x + dx, gy + dy, 2, 2, '#ff8fb8')
      );
    },
    xedap(ctx, x, gy) {
      ring(ctx, x - 4, gy - 3, 3, '#333');
      ring(ctx, x + 4, gy - 3, 3, '#333');
      R(ctx, x - 4, gy - 3, 5, 1, '#2e86de');
      R(ctx, x - 1, gy - 6, 1, 3, '#2e86de');
      R(ctx, x - 1, gy - 6, 5, 1, '#2e86de');
      R(ctx, x + 3, gy - 6, 1, 3, '#2e86de');
      R(ctx, x - 2, gy - 7, 2, 1, '#333');
      R(ctx, x + 3, gy - 8, 2, 1, '#333');
    },
    xemay(ctx, x, gy) {
      blob(ctx, x - 5, gy - 2, 2, '#333');
      blob(ctx, x + 5, gy - 2, 2, '#333');
      R(ctx, x - 5, gy - 6, 10, 3, '#c0392b');
      R(ctx, x - 6, gy - 7, 5, 1, '#3d3d3d');
      R(ctx, x + 3, gy - 9, 1, 4, '#555');
      R(ctx, x + 2, gy - 10, 3, 1, '#555');
      R(ctx, x + 5, gy - 7, 1, 1, '#ffe08a');
    },
  };

  for (const id of Object.keys(DECOR)) {
    const draw0 = DECOR[id];
    DECOR[id] = function (ctx, x, gy, t, env) {
      if (!frameOf(id)) return draw0(ctx, x, gy, t, env);
      if (id === 'denlong' && env && env.night) blob(ctx, x + 2, gy - 11, 5, 'rgba(255,120,80,0.25)');
      if (!spr(ctx, id, x, gy, 1)) draw0(ctx, x, gy, t, env);
    };
  }

  function drawChest(ctx, x, gy, t, rare) {
    const b = Math.round(Math.abs(Math.sin(t * 3)) * 2);
    const y = gy - b;
    if (frameOf(rare ? 'chest_rare' : 'chest')) {
      R(ctx, x - 4, gy, 9, 1, 'rgba(0,0,0,0.25)');
      if (spr(ctx, rare ? 'chest_rare' : 'chest', x, y, 1)) return;
    }
    R(ctx, x - 4, y - 6, 9, 6, rare ? '#5b3b8c' : '#8e5a2b');
    R(ctx, x - 4, y - 8, 9, 2, rare ? '#7a52b8' : '#a86b33');
    R(ctx, x - 4, y - 4, 9, 1, '#f1c40f');
    R(ctx, x - 1, y - 5, 3, 2, '#f1c40f');
    R(ctx, x - 4, gy, 9, 1, 'rgba(0,0,0,0.25)');
  }

  // ---------------- HÌNH RIÊNG TỪNG TỈNH ----------------
  // art/index.js: window.PROVINCE_ART = { <tỉnh>: { img, frames, buildings: [{key, name, row}], backdrop: [{key, x}], ground } }
  // Ảnh từng tỉnh chỉ nạp khi cần. Công trình đăng ký vào BUILDINGS với key "<tỉnh>/<id>".
  const PROV = window.PROVINCE_ART || {};
  const provImg = {};
  function provAtlas(id) {
    if (!PROV[id]) return null;
    if (!provImg[id]) { provImg[id] = new Image(); provImg[id].src = PROV[id].img; }
    return provImg[id];
  }
  function sprProv(ctx, id, key, cx, gy, dir) {
    const A = PROV[id], img = provAtlas(id), f = A && A.frames[key];
    if (!f || !img.complete || !img.naturalWidth) return false;
    const [sx, sy, sw, sh] = f;
    const w = sw / 2, h = sh / 2;
    const x0 = Math.round(cx - w / 2), y0 = Math.round(gy - h);
    if (dir < 0) {
      ctx.save(); ctx.translate(x0 + w, y0); ctx.scale(-1, 1);
      ctx.drawImage(img, sx, sy, sw, sh, 0, 0, w, h);
      ctx.restore();
    } else ctx.drawImage(img, sx, sy, sw, sh, x0, y0, w, h);
    return true;
  }
  for (const [id, A] of Object.entries(PROV)) {
    for (const b of A.buildings) {
      const f = A.frames[b.key];
      BUILDINGS[b.key] = {
        name: b.name,
        province: id,
        h: () => (f ? Math.round(f[3] / 2) : 20),
        w: () => (f ? Math.round(f[2] / 2) : 24),
        draw(ctx, cx, gy) { sprProv(ctx, id, b.key, cx, gy, 1); },
      };
    }
  }
  const provinceArt = (id) => PROV[id] || null;
  function drawBackdrop(ctx, id, base) {
    const A = PROV[id];
    if (!A || !A.backdrop) return;
    for (const p of A.backdrop) sprProv(ctx, id, p.key, p.x, base + (p.dy || 0), p.flip ? -1 : 1);
  }

  // ---------------- NPC BẢN ĐỊA ----------------
  // npc.js (sinh từ art-src/build_npc.py): window.NPC_ART = { img, frames: {"<tỉnh>/<id>": [x,y,w,h]}, list: {<tỉnh>: [...]} }
  const NPCA = window.NPC_ART || null;
  let npcImg = null;
  const npcList = (id) => (NPCA && NPCA.list[id]) || [];
  const npcSize = (key) => { const f = NPCA && NPCA.frames[key]; return f ? [f[2] / 2, f[3] / 2] : [8, 14]; };
  // tâm đáy (cx, gy); dir < 0 lật ngang; lift = nhấp nhô (px logic)
  function drawNpc(ctx, key, cx, gy, dir, lift) {
    const f = NPCA && NPCA.frames[key];
    if (!f) return;
    if (!npcImg) { npcImg = new Image(); npcImg.src = NPCA.img; }
    if (!npcImg.complete || !npcImg.naturalWidth) return;
    const [sx, sy, sw, sh] = f;
    const w = sw / 2, h = sh / 2;
    const x0 = Math.round(cx - w / 2), y0 = Math.round(gy - h - (lift || 0));
    R(ctx, Math.round(cx - w / 2 + 2), gy, Math.round(w - 4), 1, 'rgba(0,0,0,0.18)');
    if (dir < 0) {
      ctx.save(); ctx.translate(x0 + w, y0); ctx.scale(-1, 1);
      ctx.drawImage(npcImg, sx, sy, sw, sh, 0, 0, w, h);
      ctx.restore();
    } else ctx.drawImage(npcImg, sx, sy, sw, sh, x0, y0, w, h);
  }

  window.ART = { R, spr, provinceArt, drawBackdrop, provAtlas, npcList, npcSize, drawNpc, blob, ring, BUILDINGS, HATS, PETS, DECOR, drawVillager, drawLevelMarks, drawChest };
})();
