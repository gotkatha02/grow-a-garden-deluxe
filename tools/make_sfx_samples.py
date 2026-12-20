#!/usr/bin/env python3
"""Real recorded sound effects for the game (owner 2026-12-20: "อยากได้เสียงที่สมจริง หาโหลดในเน็ตก็ได้").

Takes free sound packs (CC0, plus Meta's Oculus Audio Pack 01 under CC BY 4.0), trims silence, levels every file the same
way (loudest 50 ms in the phone band at -18 dBFS, peak at most -1 dBFS), and writes them as small mono AAC files:
    assets/audio/sfx/<key>_<n>.m4a      one file per variant
    js/sfx_smp.js                       window.SFX_SMP = {keys:{key:count}, lay:{sound:[[key, gain, when, at], ...]}, syn:{sound:1}}
    assets/audio/sfx/SOURCES.tsv        which pack and file every variant came from (credits: CREDITS_AUDIO.md)
tools/sfx_trim.json = per-sound gain so each recorded sound sits 2 dB above its old synthesised level as a phone speaker plays it
(tools/level_sfx.py measures and rewrites it; run this script again afterwards).
js/sfx.js plays these layers when they are loaded and falls back to its synthesised sound until then.

usage: python3 tools/make_sfx_samples.py <folder with the cloned packs>
  <folder>/kenney  = github.com/zuujis-cc0/opengameart-kenney-sound-effect
  <folder>/meta    = github.com/facebookincubator/meta-open-sound (sparse: corpora/oculus-audio-pack/ogg)
  <folder>/man/oga, oga-3, oga-8 … oga-12 = github.com/zuujis-cc0/opengameart-sound-effect(-N) (sparse checkouts)
"""
import glob, json, os, subprocess, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/snd_src'
OUT = os.path.join(ROOT, 'assets/audio/sfx')
SR = 44100

KI = 'kenney/interface-sounds/kenney_interfaceSounds/Audio/'
KR = 'kenney/50-rpg-sound-effects/RPGsounds_Kenney/OGG/'
M = 'meta/corpora/oculus-audio-pack/ogg/'
C = 'man/oga/150-combat-sound-effects/150gameeffectsounds/'
R80 = 'man/oga-10/80-cc0-rpg-sfx/80-CC0-RPG-SFX_0/'
BF = 'man/oga-10/75-cc0-breaking-falling-hit-sfx/sfx_breaking_and_falling/'
WS = 'man/oga-10/40-cc0-water-splash-slime-sfx/water-splash-slime-sfx/'

# key -> ([glob patterns], max length s)
S = {
    'click':   ([M + 'UIClick_CasualPopsConfirm_OS_01.ogg'], .4),
    'tab':     ([KI + 'select_00[34].ogg'], .4),
    'page':    ([M + 'WHSH_WhooshSmall_OS_0*.ogg'], .6),
    'back':    ([M + 'UIClick_MagicalBack_OS_01.ogg'], .8),
    'open':    ([M + 'UIClick_MagicalOpen_OS_01.ogg'], 1.0),
    'close':   ([M + 'UIClick_MagicalClose_OS_01.ogg'], .8),
    'err':     ([M + 'UIAlert_MagicalError_OS_01.ogg'], .9),
    'ok':      ([M + 'UIClick_MagicalConfirm_OS_01.ogg'], 1.0),
    'switch':  ([KI + 'switch_00[1-3].ogg'], .4),
    'tip':     ([KI + 'question_001.ogg'], .6),
    'gem':     ([R80 + 'item_gem_0*.ogg'], 1.0),
    'equip':   ([KR + 'beltHandle[12].ogg'], .7),
    'glass':   ([KI + 'glass_00[1-3].ogg'], .8),
    'book':    ([KR + 'bookFlip[123].ogg'], .6),
    'coins':   ([M + 'OBJCoin_CoinDrop_OS_01.ogg', KR + 'handleCoins*.ogg'], 1.0),
    'bell_up': ([M + 'UIMisc_BelltreeUp_OS_01.ogg'], 2.0),
    'lvup':    ([M + 'MUSCStngr_LevelUpMallet_OS_01.ogg'], 3.0),
    'lvup_big': ([M + 'MUSCStngr_LevelUpOrchestral_OS_01.ogg'], 4.0),
    'spell':   ([M + 'MAGSpel_MagicSpell_OS_0*.ogg'], 2.0),
    'snare':   ([M + 'MUSCStngr_MarchingSnare_OS_01.ogg'], 2.0),
    'pick':    ([KI + 'pluck_00[12].ogg', KI + 'select_005.ogg'], .4),
    'pick_ult': ([KI + 'confirmation_001.ogg'], .7),
    'cancel':  ([M + 'UIClick_CasualPopsBack_OS_01.ogg'], .5),
    'unsheath': ([M + 'WEAPSwrd_SwordScrape_OS_0*.ogg'], 1.0),
    'swoosh':  ([M + 'SWSH_Swoosh_OS_0*.ogg'], .5),
    'whoosh':  ([M + 'WHSH_WhooshMedium_OS_0*.ogg'], .9),
    'whoosh_s': ([M + 'WHSH_WhooshSmall_OS_0*.ogg'], .5),
    'cast':    (['man/oga-11/magic-spell-sfx/magical_*.ogg'], 1.2),
    'charge':  ([C + '04_magic_spells/Retro Charge Magic 11_s05.wav', C + '04_magic_spells/Retro Charge StereoUP 01_s05.wav'], 1.2),
    'shieldhit': (['man/oga-9/10-impactshield-blocks/impact_-_starninjas/impact.*.ogg'], .6),
    'punch':   ([M + 'FGHTImpt_PunchRegular_OS_0*.ogg'], .5),
    'punch_h': ([M + 'FGHTImpt_PunchHarder_OS_0*.ogg'], .6),
    'punch_x': ([M + 'FGHTImpt_PunchHardest_OS_01.ogg', C + '01_combat_melee/impact_punch_heavy_00*.wav'], .7),
    'clash':   ([M + 'WEAPSwrd_SwordClash_OS_01.ogg', 'man/oga-9/20-sword-sound-effects-attacks-and-clashes/sword_clash_-_starninjas_0/sword_clash.[1-4].ogg'], .7),
    'boom':    ([C + '03_explosions_destruction/low_frequency_explosion_00*.wav', C + '03_explosions_destruction/BlastImpact_0*.wav'], 1.4),
    'fire':    ([C + '04_magic_spells/Fire Spell Impact *_s06.wav'], 1.0),
    'wind':    ([C + '04_magic_spells/Wind Spell Impact *_s07.wav'], 1.0),
    'poison':  ([WS + 'slime_0[1-6].ogg'], .8),
    'earth':   ([C + '04_magic_spells/Earth Spell Impact *_s07.wav'], 1.0),
    'thunder': ([C + '04_magic_spells/Lightning Spell Impact *_s06.wav'], 1.0),
    'ice':     ([C + '04_magic_spells/Ice Spell Impact *_s06.wav'], 1.0),
    'water':   ([C + '04_magic_spells/Water Spell Impact *_s06.wav'], 1.0),
    'light':   ([C + '04_magic_spells/Healing Spell Impact 1[0-4]_s08.wav'], 1.0),
    'dark':    (['man/oga-12/3-dark-magic-spells/dark_magic/dark_magic/fout-0*.flac'], 1.2),
    'collapse': ([BF + 'bfh1_falling_0[1-4].ogg'], 1.0),
    'shatter': ([C + '03_explosions_destruction/BreakGlass_0*.wav', C + '03_explosions_destruction/Break_0*.wav'], 1.2),
    'slice':   ([C + '01_combat_melee/knife_slice*.wav', KR + 'knifeSlice*.ogg'], .6),
    'bubble':  ([WS + 'bubble_0*.ogg'], .6),
    'blade':   ([R80 + 'blade_0*.ogg'], .8),
    'cure':    (['man/oga-8/cure-magic/curemagic/Cure*.wav'], 1.5),
    'powerup': ([M + 'UIMisc_Powerup_OS_0*.ogg'], 1.5),
    'growl':   ([M + 'CREAMnstr_CreatureCreepy_OS_0*.ogg'], 1.6),
    'boing':   ([M + 'TOONBoing_BounceCartoony_OS_0*.ogg'], .6),
    'slime':   ([WS + 'slime_(0[7-9]|1[0-2]).ogg'], .7),
    'chain':   ([R80 + 'chain_0*.ogg'], .8),
    'beam':    ([C + '04_magic_spells/EnergyZap_s01.wav', C + '04_magic_spells/HeavyZap_s01.wav'], 1.2),
    'insect':  (['man/oga-3/insect-sounds/insect/insect*.ogg'], 1.0),
    'rockhit': ([BF + 'bfh1_rock_hit_01.ogg', BF + 'bfh1_hit_0[1-4].ogg'], .6),
    'fall':    ([BF + 'bfh1_falling_0[5-7].ogg'], 1.2),
    'win':     ([M + 'MUSCStngr_VictoryOrchestral_OS_01.ogg'], 6.0),
    'win_big': ([M + 'MUSCStngr_VictoryOrchestral_OS_0[23].ogg'], 7.0),
    'lose':    ([M + 'MUSCStngr_LossOrchestral_OS_01.ogg'], 6.0),
}

# sound name in js/sfx.js -> layers [key, gain, when ('' | 'big' | 'crit' | 'nobig'), start s]
H = lambda k, g=1: [[k, g, '', 0], ['punch', .55, '', 0], ['boom', .8, 'big', 0], ['clash', .6, 'crit', 0]]
L = {
    'tap': [['click', .8, '', 0]], 'tab': [['tab', .8, '', 0]], 'page': [['page', .6, '', 0]], 'back': [['back', .8, '', 0]],
    'open': [['open', .8, '', 0]], 'close': [['close', .8, '', 0]], 'no': [['err', .8, '', 0]], 'toggle': [['switch', .8, '', 0]],
    'toggleOff': [['switch', .7, '', 0]], 'select': [['ok', .8, '', 0]], 'tip': [['tip', .6, '', 0]],
    'gem': [['gem', .9, '', 0]], 'gem_off': [['glass', .6, '', 0]], 'item': [['equip', .9, '', 0], ['gem', .4, '', .05]],
    'node': [['glass', .7, '', 0]], 'node_off': [['glass', .55, '', 0]], 'coin': [['coins', .8, '', 0]], 'reward': [['bell_up', .7, '', 0]],
    'exp': [['book', .8, '', 0]], 'levelup': [['lvup', .8, '', 0]], 'ascend': [['lvup_big', .8, '', 0]],
    'summon': [['spell', .9, '', 0], ['bell_up', .7, '', .9]], 'start': [['unsheath', .7, '', 0], ['snare', .7, '', .15]],
    'cmd_b': [['pick', .8, '', 0]], 'cmd_s': [['pick', .8, '', 0]], 'cmd_u': [['pick_ult', .8, '', 0]], 'cancel': [['cancel', .8, '', 0]],
    'action': [['unsheath', .8, '', 0], ['whoosh', .5, '', .1]], 'swing': [['swoosh', .8, '', 0]], 'cast': [['cast', .7, '', 0]],
    'ult': [['charge', .7, '', 0], ['whoosh', .7, '', .35]], 'block': [['shieldhit', .9, '', 0]],
    'hit_phys': [['punch_h', 1, '', 0], ['boom', .8, 'big', 0], ['clash', .7, 'crit', 0]],
    'hit_fire': H('fire'), 'hit_wind': H('wind'), 'hit_poison': H('poison', .8), 'hit_earth': H('earth'), 'hit_thunder': H('thunder'),
    'hit_ice': H('ice'), 'hit_water': H('water'), 'hit_light': H('light'), 'hit_dark': H('dark'),
    'kill': [['collapse', .8, '', 0], ['punch_x', .7, '', 0]], 'break': [['shatter', .9, '', 0], ['punch_x', .6, '', 0]],
    'shard': [['gem', .8, '', 0]], 'wound': [['slice', .8, '', 0]], 'ripe': [['bubble', .7, '', 0]],
    'harvest': [['blade', .8, '', 0], ['punch_h', .6, '', 0]], 'heal': [['cure', .7, '', 0]], 'shield': [['powerup', .6, '', 0]],
    'absorb': [['shieldhit', .7, '', 0]], 'follow': [['whoosh_s', .8, '', 0]], 'aim_big': [['growl', .8, '', 0]],
    'en_lunge': [['swoosh', .7, '', 0]], 'en_charge': [['whoosh', .8, '', 0], ['insect', .5, '', 0]], 'en_hop': [['boing', .5, '', 0]],
    'en_pebble': [['whoosh_s', .7, '', 0]], 'en_slime': [['slime', .7, '', 0]], 'en_tendril': [['whoosh', .7, '', 0], ['chain', .4, '', .05]],
    'en_beam': [['beam', .7, '', 0]], 'en_wave': [['whoosh', .9, '', 0], ['growl', .6, '', 0]], 'en_sound': [['insect', .8, '', 0]],
    'en_spore': [['bubble', .7, '', 0]],
    'hurt': [['punch_h', .9, '', 0], ['boom', .7, 'big', 0]], 'hurt_slime': [['slime', .7, '', 0], ['punch', .7, '', 0]],
    'hurt_pebble': [['rockhit', .8, '', 0], ['punch', .6, '', 0]], 'hurt_beam': [['boom', .9, '', 0], ['punch_x', .6, '', 0]],
    'hurt_tendril': [['slice', .7, '', 0], ['punch', .7, '', 0]], 'hurt_spore': [['bubble', .6, '', 0], ['punch', .7, '', 0]],
    'hurt_sound': [['punch_h', .9, '', 0]], 'down': [['fall', .8, '', 0]],
    'win': [['win', .75, '', 0]], 'win_boss': [['win_big', .8, '', 0]], 'lose': [['lose', .75, '', 0]], 'lv_up': [['lvup', .75, '', 0]],
}
# sounds that also keep their synthesised part (musical cues that carry meaning: stars ringing in, harvest chime)
SYN = ['harvest', 'win']


def decode(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def band(x):
    # what a phone speaker plays: one-pole high-pass 350 Hz then low-pass 9 kHz (same as tools/level_sfx.py)
    from scipy.signal import lfilter
    aH = np.exp(-2 * np.pi * 350 / SR); aL = np.exp(-2 * np.pi * 9000 / SR)
    h = lfilter([aH, -aH], [1, -aH], x); return lfilter([1 - aL], [1, -aL], h)


def tidy(x, maxlen):
    a = np.abs(x)
    if a.max() < 1e-4: raise ValueError('silent')
    th = a.max() * 10 ** (-50 / 20)
    on = np.nonzero(a > th)[0]
    s = max(0, on[0] - int(.004 * SR)); e = min(len(x), on[-1] + int(.05 * SR))
    x = x[s:e][:int(maxlen * SR)]
    f = min(len(x) // 4, int(.04 * SR)); x[-f:] *= np.linspace(1, 0, f) ** 2
    y = band(x); w = int(.05 * SR); p = np.convolve(y * y, np.ones(w) / w, 'valid') if len(y) > w else np.array([np.mean(y * y)])
    rms = np.sqrt(p.max()); x = x * (10 ** (-18 / 20) / max(rms, 1e-6))
    pk = np.abs(x).max()
    if pk > .89: x = x * (.89 / pk)
    return x


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, '*.m4a')): os.remove(f)
    keys, rows = {}, []
    import re
    for k, (pats, mx) in S.items():
        files = []
        for p in pats:
            if '(' in p:   # regex in the file name part
                d, rx = p.rsplit('/', 1); files += sorted(f for f in glob.glob(os.path.join(SRC, d, '*')) if re.fullmatch(rx, os.path.basename(f)))
            else: files += sorted(glob.glob(os.path.join(SRC, p)))
        if not files: sys.exit('no files for ' + k)
        for i, f in enumerate(files[:6]):
            x = tidy(decode(f), mx)
            dst = os.path.join(OUT, f'{k}_{i}.m4a')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'aac', '-b:a', '80k', dst],
                           input=x.astype(np.float32).tobytes(), check=True)
            rows.append(f'{k}_{i}.m4a\t{os.path.relpath(f, SRC)}\t{len(x) / SR:.2f}')
        keys[k] = min(len(files), 6)
    tp = os.path.join(ROOT, 'tools/sfx_trim.json')
    trim = json.load(open(tp)) if os.path.exists(tp) else {}
    lay = {n: [[k, round(g * trim.get(n, 1), 3), w, at] for k, g, w, at in ls] for n, ls in L.items()}
    for n, ls in L.items():
        for k in ls:
            if k[0] not in keys: sys.exit(f'{n}: unknown key {k[0]}')
    open(os.path.join(OUT, 'SOURCES.tsv'), 'w').write('file\tsource (pack/file)\tlength s\n' + '\n'.join(rows) + '\n')
    js = ('// made by tools/make_sfx_samples.py — real recorded sounds (CC0 + CC BY 4.0, credits in CREDITS_AUDIO.md); js/sfx.js plays them\n'
          'window.SFX_SMP = ' + json.dumps({'dir': 'assets/audio/sfx/', 'keys': keys, 'lay': lay, 'syn': {n: 1 for n in SYN}}, separators=(',', ':')) + ';\n')
    open(os.path.join(ROOT, 'js/sfx_smp.js'), 'w').write(js)
    tot = sum(os.path.getsize(f) for f in glob.glob(os.path.join(OUT, '*.m4a')))
    print(f'{len(keys)} keys, {len(rows)} files, {tot / 1e6:.2f} MB, {len(L)} sounds use them')


if __name__ == '__main__':
    main()
