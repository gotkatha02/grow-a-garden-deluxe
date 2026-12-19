#!/usr/bin/env python3
"""Build the talent tree web (ผังพรสวรรค์แบบใย, owner's choice 2026-12-19) into data/build_th.json.

Writes talent_tree (6 regions, nodes with x/y, edges, 5 role starts, 12 keystones), heroes[*].start, and
builds[*].tree = {keys, nodes}: a connected 40-point path found from each hero's PLAN below (keystones, regions
to stay in, stat weights). Edit the tables here and rerun, then run tools/check_build.py. Nothing here changes a kit.
Usage: python3 tools/make_tree.py
"""
import json, math, os
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, 'data', 'build_th.json')
POINTS, MAX_KEYS = 40, 2

# The six hearts of the first tree, word for word, are now six of the twelve keystones.
OLD = {
    'ไม่ถอย': dict(effect='ดาเมจทุกท่า +25%', cost='ดาเมจที่ได้รับ +25%', needs='hit',
                   play='ตัวหลักตีแรงขึ้นแต่บางลง ทีมต้องมีคนยั่วหรือโล่ให้ก่อนช่วงศัตรู โดยเฉพาะรอบท่าใหญ่',
                   worth='ทีมมีแท็งก์หรือโล่คอยกัน ได้ +25% ทุกท่า แลกกับโดนตีแรงขึ้นเท่ากัน'),
    'พิษซึม': dict(effect='แผลของตัวนี้ทำดาเมจ +40%', cost='ใครเก็บเกี่ยวแผลของตัวนี้ ดาเมจเก็บเกี่ยว −40%', needs='wound',
                   play='ทีมแผลแยกเป็นสองแบบ: ทีมพิษซึมปล่อยแผลกัดทุกรอบไม่ต้องเก็บ ทีมเก็บเกี่ยวให้คนฝังเลือกทางอื่น',
                   worth='ทีมไม่มีคนเก็บเกี่ยว แผลสุก 3 ทำดาเมจ 60% เป็น 84% ATK ต่อรอบต่อแผล'),
    'ตามไม่ลดละ': dict(effect='ตีตามครั้งแรกของตัวนี้ในแต่ละรอบ ตีซ้ำอีกครั้ง 50% (ดาเมจและลดเกราะเท่านั้น นับเป็นการโจมตี 1 ครั้ง)',
                       cost='สกิลแพงขึ้น 10', needs='follow',
                       play='ต้องมีตีตามในชุดสกิล หรือมีคนส่งสัญญาณให้ ยอมใช้สกิลช้าลงเพื่อให้ตีตามคุ้มขึ้น',
                       worth='ตีตาม 100% ได้อีก 50% ทุกรอบ และนับเพิ่มให้ปิดเกมอีก 1 ครั้ง'),
    'รอจังหวะ': dict(effect='ใช้อัลติตอนแต้มทีมเต็ม อัลติแรง +50% (ดาเมจ ฮีล โล่ และบัฟที่เป็น %)', cost='ใช้ตอนแต้มทีมไม่เต็ม อัลติ −20%',
                     needs='ult', play='ทีมเก็บแต้มให้เต็มแล้วปล่อยอัลติใหญ่ ตัวอื่นในทีมได้ใช้อัลติน้อยลง',
                     worth='อัลติเป้าเดี่ยว 450% เป็น 675% (ใส่ทุ่มสุดตัวด้วยเป็น 900%) แลกกับเว้นอัลติ 1–2 รอบ'),
    'ผู้คุ้มกัน': dict(effect='เพื่อนที่ได้ฮีล โล่ หรือบัฟจากตัวนี้ รับดาเมจ −20% จนจบรอบ (ไม่ซ้อนกับผู้คุ้มกันของตัวอื่น)',
                       cost='ดาเมจของตัวนี้ −30%', needs='ally',
                       play='ใส่ฮีลหรือบัฟให้ตัวที่ป้ายเจตนาบอกว่าจะโดนตี ต้องลงมือก่อนช่วงศัตรู จึงไม่เข้ากับนาฬิกาเดินกลับ',
                       worth='ท่าใหญ่ 220% เหลือ 176% ต่อคน ท่าที่ใส่ทั้งทีมลดให้ทุกคน'),
    'ยืนรับ': dict(effect='ตอนตั้งรับ (สั่งเองหรือไม่ได้สั่ง) ติดยั่วจนจบรอบ',
                   cost='ตั้งรับแล้วรับดาเมจมากขึ้น 10 จุด (50% เป็น 60% หรือ 25% เป็น 35% เมื่อมีป้อมตั้งรับ)', needs='no_taunt_item',
                   play='รอบที่ไม่ใช้สกิล ปล่อยไว้ไม่ต้องสั่งก็ยังดึงศัตรูมาที่ตัวเอง ตัวที่มีเกจความแค้นได้แค้นจากการรับแทน',
                   worth='แท็งก์ที่ใช้สกิลยั่วรอบเว้นรอบได้ยั่วทุกรอบ ตัวทนที่ไม่ใช่แท็งก์ (แรด) กลายเป็นตัวกันได้'),
}
NEW = {
    'ทุบไม่ยั้ง': dict(effect='ลดเกราะ +50%', cost='ดาเมจใส่ศัตรูที่เกราะยังไม่แตก −20%', needs='hit',
                       play='ทุบเกราะให้แตกเร็วแล้วค่อยถล่ม ตัวที่ต้องตีศัตรูเกราะเต็มบ่อยจะเสียเปรียบ',
                       worth='เกราะแตกเร็วขึ้นราวหนึ่งในสาม ตัวเปิดเกราะและตัวหลักสายทุบเกราะได้เศษเกราะเร็วขึ้น'),
    'เร่งเพาะ': dict(effect='แผลที่ตัวนี้ฝังเริ่มที่สุก 2', cost='แผลของตัวนี้อยู่สั้นลง 1 รอบ', needs='wound',
                     play='แผลพร้อมเก็บเกี่ยวตั้งแต่รอบที่ฝัง ตัวเก็บเกี่ยวไม่ต้องรอ แต่แผลหายเร็ว ต้องเก็บให้ทัน',
                     worth='ทีมที่เก็บเกี่ยวทุกรอบ ได้แผลสุกเร็วขึ้น 1 รอบโดยไม่ต้องมีตัวเร่งสุก'),
    'ล่าเดี่ยว': dict(effect='ดาเมจท่าเป้าเดี่ยว +40%', cost='ดาเมจท่าที่โดนหลายเป้า −30%', needs='single',
                      play='ตัวที่ทำดาเมจใส่เป้าเดียวเป็นหลัก เช่นล็อกเป้า ยิงตาม หรือฆ่าบอส ยอมให้ท่ากวาดแถวเบาลง',
                      worth='สู้บอส ท่าเป้าเดี่ยว 100% เป็น 140% แต่ท่าที่กวาดทั้งแถวเหลือ 70%'),
    'เก็บแรง': dict(effect='ตีธรรมดาได้พลังงาน +15', cost='ดาเมจตีธรรมดา −30%', needs='basic_hit',
                    play='ตีธรรมดากลายเป็นท่าเติมพลัง ใช้สกิลได้ถี่ขึ้น',
                    worth='ตีธรรมดาครั้งหนึ่งได้พลังงาน 35 แทน 20 สกิลที่ใช้ 40–45 ใช้สลับกับตีธรรมดาได้ทุกรอบ'),
    'เสียสละ': dict(effect='ฮีลและโล่ที่ใส่เพื่อน +30%', cost='HP ของตัวนี้ −20%', needs='ally_any',
                    play='ฮีลเลอร์และตัวโล่ที่ยืนหลัง ยอมบางลงเพื่อให้เพื่อนทน',
                    worth='ฮีลหรือโล่ 100% เป็น 130% ทุกครั้ง คุ้มเมื่อทีมมีแท็งก์ดึงศัตรูไว้'),
    'หินผา': dict(effect='HP +40%', cost='ดาเมจ ฮีล และโล่ของตัวนี้ −20%', needs='none',
                  play='แท็งก์ที่หน้าที่หลักคือยืนรับ ไม่ได้พึ่งท่าของตัวเอง',
                  worth='HP ขึ้นเกือบครึ่ง แลกกับท่าของตัวเองเบาลงหนึ่งในห้า'),
}
KEYTEXT = {**OLD, **NEW}
NEED_TH = {'hit': 'มีท่าที่ทำดาเมจ', 'wound': 'ฝังแผลได้ และไม่ได้ถือแผลไม่ปิด',
           'follow': 'มีการตีตาม (ชุดสกิล เจมรับไม้หรือตีรัว หรือไอเทมเงาตามติด)', 'single': 'มีท่าโจมตีเป้าเดี่ยว',
           'ult': 'อัลติมีดาเมจ ฮีล โล่ หรือบัฟ', 'basic_hit': 'ตีธรรมดาทำดาเมจ และไม่ได้ถือกลองสัญญาณ',
           'ally': 'มีท่าที่ฮีล โล่ หรือบัฟให้เพื่อน และไม่ได้ถือนาฬิกาเดินกลับ', 'ally_any': 'มีท่าที่ฮีล โล่ หรือบัฟให้เพื่อน',
           'no_taunt_item': 'ไม่ได้ถือตราล่อเป้า', 'none': 'ใช้ได้ทุกตัว'}

# Regions clockwise from the top. L lane faces the region before, R lane the region after.
# lane = (name, small stat, last small stat, notable, notable stats, keystone)
REGIONS = [
    dict(id='fang', name='เขี้ยว', theme='ตีตรงและทุบเกราะ', angle=-90, gate='ATK +2%', a1='ATK +2%', M='ดาเมจใส่บอส +4%',
         C=('เพชฌฆาต', ['ดาเมจใส่ศัตรูที่เลือดต่ำกว่า 35% +15%', 'ATK +3%']),
         L=('ทุบเกราะ', 'ลดเกราะ +6%', 'ดาเมจใส่ศัตรูที่เกราะแตก +4%', 'ทุบทะลวง', ['ลดเกราะ +15%', 'ดาเมจใส่ศัตรูที่เกราะแตก +6%'], 'ทุบไม่ยั้ง'),
         R=('ตีแรง', 'ATK +2%', 'ATK +2%', 'แรงหมัด', ['ATK +5%', 'ดาเมจตีธรรมดา +8%'], 'ไม่ถอย')),
    dict(id='ult', name='ไม้ตาย', theme='อัลติและพลังงาน', angle=-30, gate='อัลติแรง +3%', a1='อัลติแรง +3%', M='พลังงานเริ่มด่าน +4',
         C=('ใจนิ่ง', ['อัลติแรง +6%', 'พลังงานเริ่มด่าน +8']),
         L=('อัลติ', 'อัลติแรง +3%', 'อัลติแรง +3%', 'ระเบิดพลัง', ['อัลติแรง +10%', 'ใช้อัลติแล้วได้พลังงาน +10'], 'รอจังหวะ'),
         R=('พลังงาน', 'พลังงานเริ่มด่าน +4', 'พลังงานเริ่มด่าน +4', 'ไหลเวียน', ['ตีธรรมดาได้พลังงาน +5', 'พลังงานเริ่มด่าน +8'], 'เก็บแรง')),
    dict(id='aid', name='ผู้ช่วย', theme='ฮีล โล่ บัฟ', angle=30, gate='ฮีลและโล่ +3%', a1='บัฟที่ให้เพื่อน +3%', M='HP +3%',
         C=('ห่วงใย', ['ฮีลและโล่ +6%', 'บัฟที่ให้เพื่อน +5%']),
         L=('บัฟ', 'บัฟที่ให้เพื่อน +3%', 'บัฟที่ให้เพื่อน +3%', 'เสียงเชียร์', ['บัฟที่ให้เพื่อน +8%', 'ท่าที่ใส่เพื่อนใช้พลังงาน −5'], 'ผู้คุ้มกัน'),
         R=('ฮีลโล่', 'ฮีลและโล่ +3%', 'ฮีลและโล่ +3%', 'มือรักษา', ['ฮีลและโล่ +10%', 'HP +4%'], 'เสียสละ')),
    dict(id='rock', name='ภูผา', theme='ทนและรับแทน', angle=90, gate='HP +3%', a1='HP +3%', M='ฮีลที่ได้รับ +5%',
         C=('ไม่ล้ม', ['HP +6%', 'ฮีลที่ได้รับ +10%']),
         L=('ทน', 'HP +3%', 'HP +3%', 'กายหิน', ['HP +8%', 'ดาเมจที่ได้รับ −4%'], 'หินผา'),
         R=('ป้องกัน', 'ดาเมจที่ได้รับ −2%', 'โล่ที่ได้รับ +6%', 'เกราะหนา', ['ดาเมจที่ได้รับ −5%', 'โล่ที่ได้รับ +12%'], 'ยืนรับ')),
    dict(id='hunt', name='ไล่ล่า', theme='ตีตามและเป้าเดี่ยว', angle=150, gate='ดาเมจตีตาม +3%', a1='ดาเมจตีตาม +3%', M='ดาเมจท่าเป้าเดี่ยว +3%',
         C=('ไม่ปล่อยเป้า', ['ดาเมจตีตาม +6%', 'ดาเมจท่าเป้าเดี่ยว +6%']),
         L=('เป้าเดี่ยว', 'ดาเมจท่าเป้าเดี่ยว +4%', 'ดาเมจท่าเป้าเดี่ยว +4%', 'จับตาย', ['ดาเมจท่าเป้าเดี่ยว +10%', 'ดาเมจใส่บอส +5%'], 'ล่าเดี่ยว'),
         R=('ตามติด', 'ดาเมจตีตาม +4%', 'ดาเมจตีตาม +4%', 'เงาไล่ล่า', ['ดาเมจตีตาม +10%', 'ตีตามแต่ละครั้งได้พลังงาน +5'], 'ตามไม่ลดละ')),
    dict(id='poison', name='พิษ', theme='แผล', angle=210, gate='ดาเมจแผล +3%', a1='ดาเมจแผล +3%', M='ดาเมจเก็บเกี่ยว +3%',
         C=('แผลลึก', ['ดาเมจแผล +6%', 'ดาเมจเก็บเกี่ยว +6%']),
         L=('แผลแรง', 'ดาเมจแผล +4%', 'ดาเมจแผล +4%', 'พิษเข้ม', ['ดาเมจแผล +10%', 'แผลที่ตัวนี้ฝังอยู่นานขึ้น 1 รอบ'], 'พิษซึม'),
         R=('เก็บเกี่ยว', 'ดาเมจเก็บเกี่ยว +4%', 'ดาเมจเก็บเกี่ยว +4%', 'เคียวคม', ['ดาเมจเก็บเกี่ยว +10%', 'ดาเมจใส่บอส +5%'], 'เร่งเพาะ')),
]
# gap after each region: role start (or a plain crossing), its spoke stat, and the bridge notable between the two regions
GAPS = [
    ('ตัวหลัก', 'carry', 'ATK +2%', 'ฟาดเต็มแรง', ['ATK +4%', 'อัลติแรง +5%']),
    ('ซัพพอร์ต', 'support', 'บัฟที่ให้เพื่อน +3%', 'พลังส่งต่อ', ['อัลติแรง +5%', 'บัฟที่ให้เพื่อน +5%']),
    ('ฮีลเลอร์', 'healer', 'ฮีลและโล่ +3%', 'โล่พี่เลี้ยง', ['ฮีลและโล่ +6%', 'HP +4%']),
    ('แท็งก์', 'tank', 'HP +3%', 'โต้กลับ', ['HP +4%', 'ดาเมจตีตาม +5%']),
    ('ซับ DPS', 'sub', 'ดาเมจตีตาม +3%', 'พิษตามรอย', ['ดาเมจแผล +5%', 'ดาเมจตีตาม +5%']),
    (None, 'cross', 'ดาเมจแผล +3%', 'เขี้ยวอาบพิษ', ['ATK +4%', 'ดาเมจแผล +6%']),
]
CROSS_STAT = 'ATK +2%'  # the inner-ring node at the gap with no role start: anyone may pass

nodes, edges = {}, []
def node(i, kind, r, deg, **kw):
    a = math.radians(deg)
    nodes[i] = dict(id=i, kind=kind, x=round(r * math.cos(a)), y=round(r * math.sin(a)), **kw)
def edge(a, b): edges.append([a, b])

ring = []
for k, R in enumerate(REGIONS):
    node(f'{R["id"]}.gate', 'small', 95, R['angle'], region=R['id'], stats=[R['gate']]); ring.append(f'{R["id"]}.gate')
    role, sid = GAPS[k][0], GAPS[k][1]
    if role: node(f'start.{sid}', 'start', 95, R['angle'] + 30, role=role, name=role); ring.append(f'start.{sid}')
    else: node('cross', 'small', 95, R['angle'] + 30, stats=[CROSS_STAT]); ring.append('cross')
for a, b in zip(ring, ring[1:] + ring[:1]): edge(a, b)

for R in REGIONS:
    rid, ang = R['id'], R['angle']
    p = lambda s: f'{rid}.{s}'
    node(p('a1'), 'small', 155, ang, region=rid, stats=[R['a1']])
    for side, sg in (('L', -1), ('R', 1)):
        lane, small, last, nn, ns, key = R[side]
        node(p(side + '1'), 'small', 212, ang + sg * 11, region=rid, lane=side, stats=[small])
        node(p(side + '2'), 'small', 268, ang + sg * 14, region=rid, lane=side, stats=[small])
        node(p(side + '3'), 'small', 322, ang + sg * 16, region=rid, lane=side, stats=[small])
        node(p(side + 'N'), 'notable', 386, ang + sg * 17, region=rid, lane=side, name=nn, stats=ns)
        node(p(side + '4'), 'small', 452, ang + sg * 14, region=rid, lane=side, stats=[last])
        node(p('K' + side), 'key', 528, ang + sg * 9, region=rid, lane=side, name=key, **KEYTEXT[key])
        for a, b in ((p('a1'), p(side + '1')), (p(side + '1'), p(side + '2')), (p(side + '2'), p(side + '3')), (p(side + '2'), p('M')),
                     (p(side + '3'), p(side + 'N')), (p(side + 'N'), p(side + '4')), (p(side + '4'), p('K' + side)),
                     (p(side + '4'), p('C'))): edge(a, b)
    node(p('M'), 'small', 300, ang, region=rid, stats=[R['M']])
    node(p('C'), 'notable', 462, ang, region=rid, name=R['C'][0], stats=R['C'][1])
    edge(p('gate'), p('a1'))

for k, R in enumerate(REGIONS):
    N2 = REGIONS[(k + 1) % 6]
    role, sid, spoke, bn, bst = GAPS[k]
    b, gap, pair = f'bridge.{R["id"]}-{N2["id"]}', R['angle'] + 30, [R['id'], N2['id']]
    node(b + '.1', 'small', 340, gap - 7, between=pair, stats=[R['R'][1]])
    node(b + '.N', 'notable', 360, gap, between=pair, name=bn, stats=bst)
    node(b + '.2', 'small', 340, gap + 7, between=pair, stats=[N2['L'][1]])
    for a, c in ((f'{R["id"]}.R3', b + '.1'), (b + '.1', b + '.N'), (b + '.N', b + '.2'), (b + '.2', f'{N2["id"]}.L3')): edge(a, c)
    node(f'spoke.{sid}', 'small', 215, gap, between=pair, stats=[spoke])
    edge(f'start.{sid}' if role else 'cross', f'spoke.{sid}'); edge(f'spoke.{sid}', b + '.N')
nodes['cross']['between'] = [REGIONS[5]['id'], REGIONS[0]['id']]

ADJ = {i: set() for i in nodes}
for a, b in edges: ADJ[a].add(b); ADJ[b].add(a)
START_OF = {n['role']: i for i, n in nodes.items() if n['kind'] == 'start'}
KEY_BY_NAME = {n['name']: i for i, n in nodes.items() if n['kind'] == 'key'}

GROUP = [('ATK', 'atk'), ('HP', 'hp'), ('ดาเมจที่ได้รับ', 'dr'), ('ลดเกราะ', 'brk'), ('ดาเมจใส่ศัตรูที่เกราะแตก', 'brk'),
         ('ดาเมจใส่บอส', 'boss'), ('ดาเมจใส่ศัตรูที่เลือดต่ำ', 'exec'), ('ดาเมจตีธรรมดา', 'basic'), ('ดาเมจแผล', 'wnd'),
         ('แผลที่ตัวนี้', 'wnd'), ('ดาเมจเก็บเกี่ยว', 'hrv'), ('ดาเมจตีตาม', 'fu'), ('ตีตามแต่ละครั้ง', 'fu'), ('ดาเมจท่าเป้าเดี่ยว', 'st'),
         ('อัลติแรง', 'ult'), ('ใช้อัลติแล้ว', 'ult'), ('พลังงานเริ่มด่าน', 'en'), ('ตีธรรมดาได้พลังงาน', 'en'), ('ฮีลและโล่', 'heal'),
         ('บัฟที่ให้เพื่อน', 'buff'), ('ท่าที่ใส่เพื่อน', 'allyen'), ('โล่ที่ได้รับ', 'shr'), ('ฮีลที่ได้รับ', 'hin')]
def group(stat):
    for pre, g in GROUP:
        if stat.startswith(pre): return g
    raise ValueError(stat)

# hero: (keystones, regions to stay in, weights). Weight keys: atk hp dr brk boss exec basic wnd hrv fu st ult en heal buff shr hin
# (allyen = cheaper moves on allies: worth what buff or en is worth to that hero)
PLAN = {
    'red': (['ไม่ถอย'], ['fang', 'ult', 'poison'], dict(atk=3, ult=3, basic=1, exec=1, boss=1, en=1)),
    'bat': (['พิษซึม', 'ไม่ถอย'], ['poison', 'fang', 'ult'], dict(wnd=3, atk=2, hin=1)),
    'scorpion': (['ไม่ถอย', 'เร่งเพาะ'], ['poison', 'fang', 'ult'], dict(hrv=3, atk=3, wnd=1, exec=1)),
    'shark': (['ตามไม่ลดละ'], ['poison', 'hunt', 'fang'], dict(fu=3, wnd=2, atk=2, st=1)),
    'peacock': (['ตามไม่ลดละ', 'ล่าเดี่ยว'], ['hunt', 'poison', 'fang'], dict(fu=3, st=3, atk=2, boss=1)),
    'octopus_captain': (['รอจังหวะ', 'ตามไม่ลดละ'], ['ult', 'fang', 'poison', 'hunt'], dict(fu=3, ult=2, atk=2)),
    'drill_ram': (['ทุบไม่ยั้ง', 'ไม่ถอย'], ['fang', 'ult', 'poison'], dict(brk=3, atk=2, st=1, ult=1)),
    'stag_beetle': (['ไม่ถอย'], ['fang', 'ult', 'poison'], dict(atk=3, brk=2, ult=2, st=1)),
    'kitsune': (['ไม่ถอย', 'รอจังหวะ'], ['fang', 'ult', 'poison'], dict(atk=3, ult=3, exec=1, en=1)),
    'wolf': (['รอจังหวะ'], ['ult', 'fang', 'poison'], dict(ult=3, atk=2, exec=1, en=1)),
    'ox_samurai': (['รอจังหวะ', 'ไม่ถอย'], ['ult', 'fang', 'poison'], dict(ult=3, atk=2, hp=2, dr=1)),
    'white_tiger': (['รอจังหวะ'], ['ult', 'aid', 'fang'], dict(ult=3, hp=3, atk=2, dr=1)),
    'blue': (['ตามไม่ลดละ', 'ล่าเดี่ยว'], ['hunt', 'poison', 'rock'], dict(fu=3, st=3, atk=1, boss=1)),
    'owl_witch': (['พิษซึม', 'เร่งเพาะ'], ['poison', 'hunt', 'fang'], dict(wnd=3, atk=1, ult=1, en=1)),
    'spider': (['ไม่ถอย'], ['poison', 'fang', 'hunt'], dict(atk=3, wnd=2, st=1, boss=1)),
    'swan': (['ตามไม่ลดละ'], ['hunt', 'poison', 'rock'], dict(fu=3, st=1, ult=1, en=1)),
    'rhino': (['ทุบไม่ยั้ง', 'ยืนรับ'], ['fang', 'rock', 'hunt', 'poison'], dict(brk=3, hp=2, dr=2, atk=1)),
    'giraffe': (['ตามไม่ลดละ'], ['hunt', 'poison', 'fang'], dict(fu=3, brk=2, atk=2)),
    'green': (['ผู้คุ้มกัน'], ['aid', 'ult', 'rock'], dict(buff=3, en=2, ult=2, heal=1)),
    'yellow': (['ผู้คุ้มกัน', 'เสียสละ'], ['aid', 'ult', 'rock'], dict(heal=3, buff=2, en=2)),
    'hyena': (['เก็บแรง'], ['ult', 'aid', 'rock'], dict(en=3, ult=1, atk=1, hp=1)),
    'owl_sage': (['เก็บแรง'], ['ult', 'fang', 'aid'], dict(en=3, brk=2, ult=1)),
    'bear_bass': ([], ['ult', 'aid', 'rock'], dict(en=3, buff=3, ult=2, heal=1)),
    'tiger': (['ไม่ถอย'], ['ult', 'fang', 'aid'], dict(atk=3, en=2, boss=1, ult=1)),
    'lace_lady': (['ผู้คุ้มกัน'], ['aid', 'ult', 'rock'], dict(buff=3, en=2, ult=2, heal=1)),
    'lion': ([], ['aid', 'ult', 'rock'], dict(buff=3, en=3, ult=1)),
    'jellyfish': (['ผู้คุ้มกัน'], ['aid', 'rock', 'ult'], dict(buff=3, hp=2, en=1, dr=1)),
    'pearl': (['ผู้คุ้มกัน', 'เสียสละ'], ['aid', 'rock', 'ult'], dict(heal=3, shr=1, hp=1, en=1)),
    'dragonfly_fairy': (['ผู้คุ้มกัน'], ['aid', 'ult', 'rock'], dict(heal=3, ult=1, en=1, hp=1)),
    'crane_samurai': (['ผู้คุ้มกัน'], ['aid', 'ult', 'rock'], dict(heal=3, ult=2, en=1)),
    'phoenix': (['ผู้คุ้มกัน', 'เสียสละ'], ['aid', 'ult', 'rock'], dict(heal=3, ult=2, en=1)),
    'betta': (['เสียสละ'], ['aid', 'rock', 'ult'], dict(heal=3, hp=1, ult=1, en=1)),
    'crow_tengu': (['หินผา'], ['rock', 'aid', 'hunt'], dict(hp=3, dr=2, atk=1, shr=1, hin=1)),
    'armadillo': (['ยืนรับ'], ['rock', 'aid', 'hunt'], dict(hp=3, dr=2, heal=2, shr=1)),
    'bull': (['ยืนรับ', 'หินผา'], ['rock', 'aid', 'hunt'], dict(hp=3, dr=2, hin=1, shr=1)),
}
ROLE = {'ตัวหลัก': ['red', 'bat', 'scorpion', 'shark', 'peacock', 'octopus_captain', 'drill_ram', 'stag_beetle', 'kitsune', 'wolf',
                    'ox_samurai', 'white_tiger'],
        'ซับ DPS': ['blue', 'owl_witch', 'spider', 'swan', 'rhino', 'giraffe'],
        'ซัพพอร์ต': ['green', 'yellow', 'hyena', 'owl_sage', 'bear_bass', 'tiger', 'lace_lady', 'lion', 'jellyfish', 'pearl'],
        'ฮีลเลอร์': ['dragonfly_fairy', 'crane_samurai', 'phoenix', 'betta'], 'แท็งก์': ['crow_tengu', 'armadillo', 'bull']}
ROLE_OF = {h: r for r, hs in ROLE.items() for h in hs}

def value(i, w):
    n = nodes[i]
    if n['kind'] not in ('small', 'notable'): return 0
    return sum(w.get(group(s), 0) for s in n['stats']) * (2.5 if n['kind'] == 'notable' else 1)

def path_to(alloc, target):
    """Fewest new nodes from the allocated set to target. Keystones and starts are walls (only one's own start is allocated)."""
    prev, q = {a: None for a in alloc}, deque(sorted(alloc))
    while q:
        u = q.popleft()
        if u == target: break
        for v in sorted(ADJ[u]):
            if v in prev or (v != target and nodes[v]['kind'] in ('key', 'start')): continue
            prev[v] = u; q.append(v)
    if target not in prev: return None
    out, u = [], target
    while u not in alloc: out.append(u); u = prev[u]
    return out[::-1]

def relevant(h, b):
    """Stat groups this hero can use with its kit and recommended gems (planner only)."""
    mv = h['moves'].values(); gems = {n for g in b['gems'].values() for n in g}
    hit = any('ตี' in m['types'] for m in mv)
    wnd = any('ฝังแผล' in m['flags'] for m in mv) or bool(gems & {'ฝังแผล', 'แผลเรื้อรัง', 'แผลลาม'})
    hrv = any('เก็บเกี่ยว' in m['flags'] for m in mv) or bool(gems & {'เก็บเกี่ยว', 'ดูดแผล'})
    fu = bool(h.get('followup')) or bool(gems & {'รับไม้', 'ตีรัว'}) or b.get('unique') == 'เงาตามติด'
    st = any('ตี' in m['types'] and 'เดี่ยว' in m['targets'] for m in mv)
    ally = any(set(m['types']) & {'ฮีล', 'โล่', 'บัฟ'} and set(m['targets']) & {'เพื่อน', 'ทีม'} for m in mv)
    return dict(atk=hit, brk=hit, boss=hit, exec=hit, basic='ตี' in h['moves']['basic']['types'], wnd=wnd, hrv=hrv, fu=fu,
                st=st, heal=ally, buff=ally, ult=True, en=True, hp=True, dr=True, shr=True, hin=True,
                allyen=any(set(m['targets']) & {'เพื่อน', 'ทีม'} for m in mv))

def plan(hid, role, keys, regions, w, rel):
    start = START_OF[role]; alloc = {start}
    for k in keys:
        p = path_to(alloc, KEY_BY_NAME[k])
        assert p and len(alloc) - 1 + len(p) <= POINTS, (hid, k)
        alloc.update(p)
    w = dict(w); w.setdefault('hp', 0.5); w.setdefault('dr', 0.3)
    for g in list(w):
        if not rel.get(g, True): print('  note:', hid, 'weight on a stat it cannot use:', g); w[g] = 0
    if rel['allyen']: w.setdefault('allyen', max(w.get('buff', 0), w.get('en', 0)))
    for g, ok in rel.items():
        if ok and not w.get(g): w[g] = 0.25   # anything the hero can use is worth a little; what it cannot use is worth nothing
    inside = lambda v: nodes[v].get('region') in regions or set(nodes[v].get('between') or ['-']) <= set(regions)
    worth = lambda v: value(v, w) * (1 if inside(v) else 0.6)
    wall = lambda v: nodes[v]['kind'] in ('key', 'start')
    while len(alloc) - 1 < POINTS:
        # PoE-planner style: the best value per point over every short path out of what is already taken
        left, best = POINTS - (len(alloc) - 1), None
        prev, q, depth = {a: None for a in alloc}, deque(sorted(alloc)), {a: 0 for a in alloc}
        while q:
            u = q.popleft()
            if depth[u] >= min(left, 7): continue
            for v in sorted(ADJ[u]):
                if v in prev or wall(v): continue
                prev[v], depth[v] = u, depth[u] + 1; q.append(v)
                path, x = [], v
                while x not in alloc: path.append(x); x = prev[x]
                val = sum(worth(x) for x in path)
                if val <= 0: continue
                score = (val / len(path), -len(path))
                if best is None or score > best[0]: best = (score, path[::-1])
        if best is None:   # the last point or two with nothing useful in reach: take the best plain neighbour
            front = sorted({v for a in alloc for v in ADJ[a] if v not in alloc and not wall(v)})
            alloc.add(max(front, key=lambda v: (worth(v), inside(v)))); continue
        alloc.update(best[1])
    alloc.discard(start)
    order = list(nodes)
    return sorted(alloc, key=order.index)

D = json.load(open(PATH, encoding='utf-8'))
D['talent_tree'] = {
    'version': 2,
    'points': POINTS,
    'max_keys': MAX_KEYS,
    'rules': [
        f'ผังใยเดียวใช้ร่วมกันทุกตัว {len(nodes)} จุด แบ่ง 6 เขต: จุดเล็กเพิ่มค่าตัวเลข · จุดเด่นมีชื่อและแรงกว่า · จุดหลักเปลี่ยนวิธีเล่นโดยแลกกับข้อเสีย',
        'จุดละ 1 แต้ม ตัวละ 40 แต้มตอนเลเวล 80 (ทุก 2 เลเวลได้ 1 แต้ม) · ทะลวงขั้น 2 เปิดให้ลงจุดหลักอันแรก ทะลวงขั้น 4 เปิดอันที่สอง · ดาวซ้ำไม่ให้แต้ม',
        'แต่ละตัวเริ่มที่จุดเริ่มตามบทบาท: ตัวหลัก ซับ DPS ซัพพอร์ต ฮีลเลอร์ แท็งก์ · ลงแต้มได้เฉพาะจุดที่ต่อกับจุดที่ลงแล้ว',
        'จุดเริ่มของบทบาทอื่นเดินผ่านไม่ได้ ต้องอ้อมไปทางเขตหรือทางเชื่อม',
        'ลงจุดหลักได้ไม่เกิน 2 อันต่อตัว และจุดหลักแต่ละอันใช้ได้กับตัวที่เข้าเงื่อนไขของมันเท่านั้น',
        'ไม่มีสายรอง ไม่เปลี่ยนชุดสกิล ★ ของเจมยังนับจากสายในชุดสกิล · จุดที่ตัวนั้นไม่มีอะไรให้เพิ่มจะไม่ทำอะไร เช่นดาเมจแผลกับตัวที่ไม่ฝังแผล',
        'ATK และ HP ของผังคูณค่าพลังพื้นฐาน · อัลติแรงนับรวมฮีล โล่ และบัฟของอัลติ · บัฟที่ให้เพื่อน +X% คือค่าบัฟแรงขึ้น X% ของค่าเดิม (ATK +20% กับ +10% เป็น +22%) · โบนัส % อื่นนับรวมกับเจม ใช้เพดาน +150% เดียวกัน',
        'รีเซ็ตฟรีนอกด่าน และบันทึกไปพร้อมชุดบิลด์ (3 ชุดต่อตัว)',
    ],
    'needs_th': NEED_TH,
    'regions': [dict(id=R['id'], name=R['name'], theme=R['theme'], angle=R['angle'], lanes=[R['L'][0], R['R'][0]]) for R in REGIONS],
    'starts': [dict(role=g[0], node=f'start.{g[1]}', angle=REGIONS[k]['angle'] + 30) for k, g in enumerate(GAPS) if g[0]],
    'nodes': list(nodes.values()),
    'edges': edges,
}
for h in D['heroes']:
    keys, regions, w = PLAN[h['id']]
    h['start'] = ROLE_OF[h['id']]
    D['builds'][h['id']]['tree'] = {'keys': [KEY_BY_NAME[k] for k in keys], 'nodes': plan(h['id'], h['start'], keys, regions, w, relevant(h, D['builds'][h['id']]))}

kinds = {}
for n in nodes.values(): kinds[n['kind']] = kinds.get(n['kind'], 0) + 1
open(PATH, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, indent=1))
print('nodes', len(nodes), kinds, '| edges', len(edges), '| builds', len(PLAN))
