# TRUMPTY's own kit (local + online moves2 only; the seeded money arena reads `moves`, proved 30/30 identical).
# Golden rule: the two-closest-fighters process the owner set on 18 Nov, plus their brief
# ("small, tricks and traps, golf club, if slammed he breaks and a glowing green powered-up version electrocutes"):
#   fsmash FORE!         Ness's home-run bat (Smash): slow wind-up, the biggest single hit he has, swung with the driver
#   sb     FAKE NEWS     Isabelle's Fishing Rod (Smash): long cast that hooks them, reels them in, throws them
#   dsmash EGG CRACK     Pikachu's Thunder body burst (Smash): he cracks open and a green surge zaps all round him
#   POWER SURGE          Tekken's Rage: from 100% damage his FORE!, FAKE NEWS and EGG CRACK come out green and stronger
#   golf club in hand    GME / BANDAR innate-prop precedent (92_v3_items INNATE), the store's modelled driver + golf swing
#   python3 patch-trumpty-kit.py js <in> <out>  |  3d <game3d in> <out>
import sys
kind, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)

if kind == '3d':
    rep("const INNATE = { mfsmai: 'katana', enforcer: 'ak', alpha: 'katana', bandar: 'bstaff', gme: 'gmegun' };",
        "const INNATE = { mfsmai: 'katana', enforcer: 'ak', alpha: 'katana', bandar: 'bstaff', gme: 'gmegun', trump: 'golfclub' };   // TRUMPTY 2 Dec: the driver")
else:
    rep("""    for (const t of T) if (t && t.slam !== undefined) t.gohome = t.slam;
  }
}
""", """    for (const t of T) if (t && t.slam !== undefined) t.gohome = t.slam;
  }
}

// 2 DEC 2026: TRUMPTY's kit (see patch-trumpty-kit.py header). moves2 only: ARENA reads `moves`.
{
  const C = CHAR_BY_ID.trump;
  if (C && C.moves2) {
    const W = C.w, Hh = C.h, PW = C.power || 1, RC = C.reach || 1, GREEN = '#5dff6a';
    const HP = (a, b, x, y, r, d, ang, bkb, kbg, o) => H(a, b, x, y, r * RC, d * PW, ang, bkb, kbg, o);
    const zap = (f, x, y, n) => { for (let i = 0; i < n; i++) Game.parts.push({ x: x + rand(-50, 50), y: y + rand(-50, 30), vx: rand(-6, 6), vy: rand(-6, 2), life: 18, max: 18, color: i % 2 ? GREEN : '#eaffd0', size: rand(5, 12), g: 0, soft: true }); };
    const surge = (f) => { Game.text(f.x, f.y - Hh - 40, 'POWER SURGE', GREEN, 1.2); Game.shock(f.x, f.y - Hh * 0.5, GREEN); zap(f, f.x, f.y - Hh * 0.5, 14); };
    const rage = (base, green) => Object.assign({}, base, { start(f) { if (f.dmg >= 100) { surge(f); return f.startMove(green); } if (base.start) base.start(f); } });

    const fore = g => ({
      total: 50, smash: true, charge: { at: 8, key: 'smash' }, clip: 'punch', shout: g ? 'FORE!' : 'FORE!', sigText: 'FORE!', color: g ? GREEN : '#ffd23f',
      hits: [HP(15, 18, W * 0.5 + 44, -Hh * 0.4, 52, g ? 25 : 20, 40, 44, g ? 112 : 104)],
      tick(f, t) {
        f.vx *= 0.75;
        if (t === 8) Sfx.swing();
        if (t === 15) { Game.shake(g ? 18 : 14); Sfx.hit(1); Game.shock(f.x + f.face * (W * 0.5 + 44), f.y - Hh * 0.4, g ? GREEN : '#ffd23f'); if (g) zap(f, f.x + f.face * (W * 0.5 + 44), f.y - Hh * 0.4, 12); }
      },
    });
    const reel = g => ({
      total: 34, holdVictim: true, clip: 'punch', sfx: 'none', shout: 'FAKE NEWS',
      tick(f, t) {
        if (t < 16) { const k = t / 16; MV2.hold(f, (W * 0.5 + 90) * (1 - k) + W * 0.55 * k, -Hh * 0.45); }
        if (t === 16) { MV2.throwV(f, { dmg: g ? 15 : 12, ang: 42, bkb: 66, kbg: g ? 80 : 70 }); Game.shake(8); Sfx.hit(0.8); if (g) zap(f, f.x + f.face * W * 0.6, f.y - Hh * 0.5, 10); }
      },
    });
    const rod = g => Object.assign(mkCgrab({ total: 40, a: 9, b: 18, x: W * 0.5 + 84, y: -Hh * 0.45, r: 44, lunge: 3, hold: reel(g) }), { shout: 'FAKE NEWS', sigText: 'FAKE NEWS', clip: 'punch' });
    const crack = g => ({
      total: 50, smash: true, charge: { at: 7, key: 'smash' }, clip: 'slam', shout: 'EGG CRACK', sigText: 'EGG CRACK', color: GREEN,
      hits: [HP(11, 15, 0, -Hh * 0.45, W * 0.5 + 58, g ? 18 : 14, 72, 48, g ? 98 : 88, { radial: true })],
      tick(f, t) {
        f.vx *= 0.7;
        if (t === 11) { Game.shake(g ? 16 : 12); Sfx.hit(0.9); Game.shock(f.x, f.y - Hh * 0.45, GREEN); zap(f, f.x, f.y - Hh * 0.45, g ? 22 : 14); }
      },
    });
    C.moves2.fsmash = rage(fore(false), fore(true));
    C.moves2.sb = rage(rod(false), rod(true));
    C.moves2.dsmash = rage(crack(false), crack(true));
    C.moves2pre = C.moves2;
  }
}
""")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', kind, dst)
