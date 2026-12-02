# GOHOME = SLAM's whole kit + BRICK HOUSE (turns into a house on down special, crushes whoever is under him).
# usage: python3 patch-slam.py <in.js> <out.js> page|sim
import sys
src, dst, kind = sys.argv[1], sys.argv[2], sys.argv[3]
s = open(src, encoding='utf-8').read()

def rep(a, b, need=True):
    global s
    n = s.count(a)
    if n == 0 and not need:
        print('skip (not in this file):', a[:60].replace('\n', ' ')); return
    assert n == 1, (a[:80], n)
    s = s.replace(a, b)

# entry: SLAM's body and physics, SLAM's AI
rep("blurb: 'The little house. Five air jumps. Open House, the Eviction Hammer, Raise the Roof and Brick House.',\n    w: 54, h: 58, walk: 5.6, air: 4.3, grav: 0.58, fall: 10.5, jump: 13.2, djump: 9.6, jumps: 5, weight: 78, power: 0.96, reach: 0.92,",
    "blurb: 'The house. Very heavy. Eviction bomb, Moving Day tackle, and Brick House: he turns into a house and crushes you.',\n    w: 70, h: 90, walk: 5.2, air: 4.0, grav: 0.74, fall: 12.5, jump: 13.8, djump: 12.4, jumps: 1, weight: 126, power: 1.18, reach: 1.08,")
rep("taunt: 'GO HOME', color: '#e8202a',\n    ai2: [['nb', 'inhale'], ['sb', 'close'], ['db', 'stone'], ['ub', 'up']],",
    "taunt: 'GO HOME', color: '#e8202a',\n    ai2: [['nb', 'grab'], ['sb', 'dash'], ['db', 'close'], ['db', 'slam'], ['ub', 'up']],")
# back throw: SLAM's (drop + pound), house names
rep("gohome:    tkb('eat',    'Back Door',            'BACK DOOR',          'GO HOME',        '#e8202a')",
    "gohome:    tkb('drop',   'Front Door Driver',    'FRONT DOOR DRIVER',  'GO HOME',        '#e8202a', 'pound')")
# SLAM's signatures (armor dash + spike dair) instead of the Kirby drag fair
rep("give('gohome',   { fair: c => sigDragFair(c, 8) });",
    "give('gohome',   { sb: c => sigArmorDash(c, 'MOVING DAY', '#e8202a', { armor: 55, speed: 10, dmg: 14 }),     dair: c => sigSpikeDair(c, 14) });")
# SLAM's styled smash + aerial (no drill, no split kick)
rep("gohome:    [['dair', 'drill', 'ROOF DRILL', { el: 'wind', col: '#e8202a' }], ['dsmash', 'splitKick', 'DOUBLE DOORS', { el: 'kick', col: '#1f4fd8' }]],",
    "gohome:    [['fsmash', 'hilt', 'DOORFRAME', { el: 'blunt', col: '#e8202a', s: 3, k: 1.06 }], ['dair', 'dive', 'ROOF DROP', { el: 'blunt', col: '#e8202a', s: 3, k: 1.12 }]],")
rep("gohome: { nb: 'OPEN HOUSE', sb: 'EVICTION HAMMER', ub: 'RAISE THE ROOF', db: 'BRICK HOUSE' }",
    "gohome: { nb: 'EVICTION', ub: 'BIG BOOT', db: 'BRICK HOUSE' }")

# the copy itself, after every fighter file has run (end of 6p_platfighter, the last engine file)
anchor = """      this.stats.tech = (this.stats.tech || 0) + 1;
    }
  };
}
"""
alias = anchor + """
// 2 DEC 2026, the owner: "find a character most similar in brawlstreet and copy all that character's moves.
// remove the kirby type moves. keep the house move ... it turns into a house if you attack downwards, so it
// becomes heavy and crushes the opponent underneath". Most similar = SLAM (70x90, very heavy, big-fisted
// grappler). GOHOME takes SLAM's finished kit -- normals, specials, signatures, grab, throws, stats, AI --
// and keeps only his own down special, BRICK HOUSE (MOCHI's stone, drawn as a brick house in 91_v3_render).
{
  const S = CHAR_BY_ID.slam, G = CHAR_BY_ID.gohome;
  if (S && G) {
    const HOUSE2 = (G.moves2 && G.moves2.db) || G.moves.db, HOUSE1 = G.moves.db;
    const KEEP = /^(id|name|title|blurb|look|taunt|color|was|story|say|role|idea|trait|voice|moves2pre|sigNames|moves|moves2)$/;
    for (const k of Object.keys(S)) if (!KEEP.test(k)) G[k] = S[k];
    const rn = (m, t) => (m ? Object.assign({}, m, { shout: t, sigText: t }) : m);
    G.moves = Object.assign({}, S.moves, { db: HOUSE1 });
    G.moves2 = Object.assign({}, S.moves2 || S.moves, { db: HOUSE2 });
    for (const M of [G.moves, G.moves2]) {
      if (M.nb) M.nb = rn(M.nb, 'EVICTION');
      if (M.sb && M.sb.shout) M.sb = rn(M.sb, 'MOVING DAY');
    }
    G.sigNames = ['EVICTION', 'MOVING DAY', 'BIG BOOT', 'BRICK HOUSE'];
    const T = [];
    try { T.push(GRAPPLE.NAMED); } catch (e) {}
    try { T.push(TK.BACK, TK.DMG, TK.ESCOF); } catch (e) {}
    try { T.push(FEEL.TUNE); } catch (e) {}
    try { T.push(BAL.REACH); } catch (e) {}
    for (const t of T) if (t && t.slam !== undefined) t.gohome = t.slam;
  }
}
"""
rep(anchor, alias)

if kind == 'page':
    rep("cut: ['turbo', 'ember', 'popcat', 'whale', 'gwei', 'bogdanoff', 'swarm', 'gohome'],",
        "cut: ['turbo', 'ember', 'popcat', 'whale', 'gwei', 'bogdanoff', 'swarm'],")
    rep("gohome: 'Air combos'", "gohome: 'Clinch'")
    rep("gohome: ['kid', 1.25]", "gohome: ['deep', 0.9]")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', kind)
