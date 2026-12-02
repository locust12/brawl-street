# TRUMP -> TRUMPTY (Trumpty Dumpty, $Trumpty partner fighter, wolverinu.fun/partner entry 21 Nov).
# Look, name and lines only. Fight numbers are untouched: trump is in ARENA.roster (the seeded money arena),
# and name/title/blurb/look/taunt are outside NetSim.digest, so the online engine does not change.
#   python3 patch-trumpty.py <game.js in> <out>
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)

rep("id: 'trump', name: 'TRUMP', title: '', blurb: 'Heavy. Tariff gold bar, yuge slam.',",
    "id: 'trump', name: 'TRUMPTY', title: 'Trumpty Dumpty', blurb: 'Takes credit for everything. Tariff gold bar, yuge slam.', taunt: 'SAD!',")
rep("look: { kind: 'dog', fur: '#f3b28a', belly: '#1f3a8a', ear: '#f0c050', dark: '#2a1a10', eye: 'side', acc: 'none' },\n    specials: c => ({\n      nb: Object.assign(mkProj({ max: 2, total: 34, at: 11, proj: { kind: 'goldbar'",
    "look: { kind: 'dog', fur: '#f08a3a', belly: '#24408f', ear: '#f2c94c', dark: '#2a1a10', eye: 'side', acc: 'none' },\n    specials: c => ({\n      nb: Object.assign(mkProj({ max: 2, total: 34, at: 11, proj: { kind: 'goldbar'")

# their own trash talk, shown over his head now and then in local matches (text only, never touches the sim)
anchor = "    for (const t of T) if (t && t.slam !== undefined) t.gohome = t.slam;\n  }\n}\n"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + """
// 2 DEC 2026: TRUMPTY's own lines, from the partner's application. Display only: Game.text, no Rng, no state.
if (typeof window !== 'undefined') {
  const TRUMPTY_LINES = ["Nobody wins like Trumpty", "You're fake news", "Total disaster", "I'm getting tired of winning",
    "Making fighting great again", "Really terrific", "You should be ashamed", "That guy is a total loser. SAD!"];
  window.TRUMPTY_LINES = TRUMPTY_LINES;
  let tl = 0;
  setInterval(() => {
    try {
      if (typeof Game === 'undefined' || !Game.fighters || Game.paused) return;
      const f = Game.fighters.find(x => x.c && x.c.id === 'trump' && x.stocks > 0);
      if (!f || f.state === 'dead') return;
      tl = (tl + 1 + Math.floor(Math.random() * 3)) % TRUMPTY_LINES.length;   // det-ok: speech bubble only
      Game.text(f.x, f.y - f.h - 34, TRUMPTY_LINES[tl], '#f2c94c', 0.9);
    } catch (e) {}
  }, 9000);
}
""")
open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst)
