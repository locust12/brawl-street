# GOHOME's full house kit. Apply AFTER patch-slam.py.
#   python3 patch-gohome-kit.py js  <game.js or sim.js in>  <out>
#   python3 patch-gohome-kit.py 3d  <game3d.mjs in>         <out>   (page only: draws the thrown brick)
# Every move copies a proven Smash / Brawlhalla move, reskinned as a part of a house. No held weapons, nothing from Kirby.
import sys
kind, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)

if kind == '3d':
    rep("  } else if (p.kind === 'goldbar') {",
        """  } else if (p.kind === 'brick') {
    // GOHOME's SHINGLE SHOT: a red roof brick, tumbling
    const m = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.1, 0.12), new THREE.MeshStandardMaterial({ color: new THREE.Color(p.color || '#c8321e'), roughness: 0.85 }));
    m.userData.spin = 0.25; g.add(m);
  } else if (p.kind === 'goldbar') {""")
else:
    rep("""    for (const t of T) if (t && t.slam !== undefined) t.gohome = t.slam;
  }
}
""", """    for (const t of T) if (t && t.slam !== undefined) t.gohome = t.slam;
  }
}

// 2 DEC 2026, later: the owner, "remove the big hammer ... NOTHING like kirby", "add more moves ... what does a house do
// ... make it more special". GOHOME's house kit. Each move is a proven move copied, then turned into part of a house:
//   dsmash FOUNDATION CRACK  Kor down-gauntlet sig (Brawlhalla): fist in the floor, bricks burst up all round
//   usmash CHIMNEY SHOT      Kor neutral-hammer sig, done with a fist: stomp pops a brick up, rising punch sends it up
//   uair   FORECLOSURE       Kor neutral-gauntlet sig: reach up, drag them down, punch them away low
//   fsmash KNOCK KNOCK       two light knocks then the big one (Smash multi-hit fsmash, e.g. Lucario / Ness timing)
//   fair   DOOR SLAM         the front door swings shut: Ganondorf's fair, slow and heavy
//   bair   BACK DOOR         Bowser's bair: big backward kill hit
//   nair   SMOKE STACK       chimney smoke spins round him: Steve / R.O.B. style multi-hit nair with a launcher
//   dtilt  WELCOME MAT       the mat is yanked: Smash low trip (Diddy / Mr. Game & Watch dtilt)
//   nb air SHINGLE SHOT      three roof bricks in a fan: Villager's slingshot / Link's spread arrows
// moves2pre still held MOCHI's v2 kit (EVICTION HAMMER mallet, OPEN HOUSE inhale); it now points at the real kit.
{
  const G = CHAR_BY_ID.gohome;
  if (G) {
    const W = G.w, Hh = G.h, BR = ['#2a4fd8', '#e8202a', '#efe6d8'];
    // the same power / reach scaling every built-in move gets (P and R in the roster builders)
    const PW = G.power || 1, RC = G.reach || 1;
    const HP = (a, b, x, y, r, d, ang, bkb, kbg, o) => H(a, b, x, y, r * RC, d * PW, ang, bkb, kbg, o);
    const bricks = (x, y, n, up) => { for (let i = 0; i < n; i++) Game.parts.push({ x: x + rand(-40, 40), y: y - rand(0, 10), vx: rand(-5, 5), vy: rand(-11, -4) * (up || 1), life: 34, max: 34, color: BR[i % 3], size: rand(8, 16), g: 0.42 }); };
    const smoke = (x, y, n) => { for (let i = 0; i < n; i++) Game.parts.push({ x: x + rand(-30, 30), y: y + rand(-30, 30), vx: rand(-2, 2), vy: rand(-2.5, -0.5), life: 30, max: 30, color: i % 2 ? '#d9dbe4' : '#9aa0b0', size: rand(14, 26), g: -0.04, soft: true }); };
    const K = {
      dsmash: {
        total: 46, smash: true, charge: { at: 7, key: 'smash' }, clip: 'slam', shout: 'FOUNDATION CRACK', sigText: 'FOUNDATION CRACK',
        hits: [HP(11, 15, 0, -Hh * 0.3, W * 0.5 + 70, 16, 80, 52, 94, { radial: true })],
        tick(f, t) { f.vx *= 0.7; if (t === 11) { Game.shake(16); Sfx.hit(1); Game.shock(f.x, f.y, '#2a4fd8'); bricks(f.x, f.y, 18); } },
      },
      usmash: {
        total: 44, smash: true, charge: { at: 5, key: 'smash' }, clip: 'uppercut', shout: 'CHIMNEY SHOT', sigText: 'CHIMNEY SHOT',
        hits: [HP(7, 9, W * 0.45, -12, 36, 3, 88, 46, 10, { rehit: 4 }), HP(12, 17, W * 0.2, -Hh - 24, 48, 15, 88, 40, 98)],
        tick(f, t) {
          f.vx *= 0.7;
          if (t === 7) { const bx = f.x + f.face * W * 0.45; Game.shake(6); Sfx.hit(0.5); Game.shock(bx, f.y, '#efe6d8'); bricks(bx, f.y, 6); }
          if (t === 12) { Game.shake(10); Sfx.hit(0.9); bricks(f.x, f.y - Hh - 20, 10, 1.3); }
        },
      },
      uair: {
        total: 40, landLag: 12, clip: 'uppercut', shout: 'FORECLOSURE', sigText: 'FORECLOSURE',
        hits: [HP(6, 10, W * 0.15, -Hh - 18, 40, 5, -90, 14, 0, { rehit: 4 }), HP(13, 17, W * 0.5 + 12, -Hh * 0.35, 40, 12, -45, 40, 74)],
        tick(f, t) { if (t === 13) { Game.shake(9); Sfx.hit(0.8); } },
      },
      fsmash: {
        total: 48, smash: true, charge: { at: 6, key: 'smash' }, clip: 'punch', shout: 'KNOCK KNOCK', sigText: 'KNOCK KNOCK', armor: 40, armorF: [12, 21],
        hits: [HP(7, 8, W * 0.5 + 22, -Hh * 0.5, 32, 3, 30, 22, 0, { rehit: 4 }), HP(12, 13, W * 0.5 + 22, -Hh * 0.5, 32, 3, 30, 22, 0, { rehit: 4 }),
               HP(17, 21, W * 0.5 + 36, -Hh * 0.5, 44, 17, 36, 42, 102)],
        tick(f, t) {
          f.vx *= 0.75;
          if (t === 7 || t === 12) { Sfx.tone(320, 240, 0.07, 'square', 0.12); Game.shake(3); }
          if (t === 17) { Game.shake(15); Sfx.hit(1); Game.shock(f.x + f.face * (W * 0.5 + 36), f.y - Hh * 0.5, '#e8202a'); bricks(f.x + f.face * (W * 0.5 + 30), f.y - Hh * 0.4, 8); }
        },
      },
      fair: {
        total: 34, landLag: 12, clip: 'punch2', shout: 'DOOR SLAM', sigText: 'DOOR SLAM',
        hits: [HP(10, 13, W * 0.5 + 26, -Hh * 0.45, 40, 15, 40, 36, 98)],
        tick(f, t) { if (t === 10) { Game.shake(10); Sfx.hit(0.85); } },
      },
      bair: {
        total: 32, landLag: 10, clip: 'kick', shout: 'BACK DOOR', sigText: 'BACK DOOR',
        hits: [HP(7, 10, -(W * 0.5 + 24), -Hh * 0.5, 34, 15, 36, 34, 98)],
        tick(f, t) { if (t === 7) { Game.shake(8); Sfx.hit(0.8); } },
      },
      nair: {
        total: 34, landLag: 8, clip: 'spin', pose: 'spin', shout: 'SMOKE STACK', sigText: 'SMOKE STACK',
        hits: [HP(3, 13, 0, -Hh * 0.5, W * 1.0, 2.5, 60, 18, 10, { radial: true, rehit: 4 }), HP(14, 17, 0, -Hh * 0.5, W * 1.05, 6.5, 45, 38, 76, { radial: true })],
        tick(f, t) { if (t >= 3 && t <= 17 && t % 2 === 0) smoke(f.x, f.y - Hh * 0.5, 2); if (t === 14) Game.shake(6); },
      },
      dtilt: {
        total: 24, clip: 'sweep', shout: 'WELCOME MAT', sigText: 'WELCOME MAT',
        hits: [HP(6, 10, W * 0.5 + 30, -8, 32, 7, 12, 34, 38)],
        tick(f, t) { if (t === 6) for (let i = 0; i < 5; i++) Game.parts.push({ x: f.x + f.face * (W * 0.5 + rand(0, 60)), y: f.y - 4, vx: f.face * rand(2, 6), vy: rand(-3, -1), life: 18, max: 18, color: '#b8462a', size: rand(6, 11), g: 0.3 }); },
      },
    };
    const SHINGLE = {
      total: 34, clip: 'punch', shout: 'SHINGLE SHOT', sigText: 'SHINGLE SHOT', sfx: 'swing',
      tick(f, t) {
        if (f.air) f.vy = Math.min(f.vy, 2);
        if (t === 10 && Game.projCount(f, 'brick') < 3) {
          for (const vy of [-5.5, -2, 1.5]) Game.spawnProj(f, { kind: 'brick', vx: 11, vy, grav: 0.25, r: 15, dmg: 5 * PW, ang: 40, bkb: 30, kbg: 42, life: 40, color: '#c8321e' });
        }
      },
    };
    for (const M of [G.moves, G.moves2]) {
      if (!M) continue;
      Object.assign(M, K);
      if (M.nb) M.nb = split2(M.nb, SHINGLE);
    }
    G.moves2pre = G.moves2;
    G.sigNames = ['EVICTION', 'SHINGLE SHOT', 'MOVING DAY', 'BIG BOOT', 'BRICK HOUSE'];
  }
}
""")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', kind, dst)
