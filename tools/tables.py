"""Build tables.html (clash calendar 1950-3000, age table, zodiac compatibility, weekday lucky colours, elements, upright and reversed tarot) and their sheet TSVs.

Usage: python3 tools/tables.py   (run from the repo root)

Clash levels follow the posters RigaRada sent on 4 Dec (ปีชง 2567 and 2570):
  100% = the sign opposite the year; ชงร่วม 50% = the other three signs of the year's group of four
  (ชวด เถาะ มะเมีย ระกา / ขาล มะเส็ง วอก กุน / ฉลู มะโรง มะแม จอ), the year's own sign first.
Schools differ; the page says so.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
Z = ['ชวด', 'ฉลู', 'ขาล', 'เถาะ', 'มะโรง', 'มะเส็ง', 'มะเมีย', 'มะแม', 'วอก', 'ระกา', 'จอ', 'กุน']
A = ['หนู', 'วัว', 'เสือ', 'กระต่าย', 'มังกร', 'งู', 'ม้า', 'แพะ', 'ลิง', 'ไก่', 'สุนัข', 'หมู']
EL = ['ไม้', 'ไฟ', 'ดิน', 'ทอง', 'น้ำ']
HARM = {0: 7, 7: 0, 1: 6, 6: 1, 2: 5, 5: 2, 3: 4, 4: 3, 8: 11, 11: 8, 9: 10, 10: 9}
BREAK = {0: 9, 9: 0, 6: 3, 3: 6, 5: 8, 8: 5, 2: 11, 11: 2, 4: 1, 1: 4, 10: 7, 7: 10}


def sign(y):
    a = (y - 4) % 12
    return a, EL[((y - 4) % 10) // 2]


def label(a):
    return f'{Z[a]} ({A[a]})'


chong = []
for y in range(1950, 3001):
    a, el = sign(y)
    others = sorted({(a + 3) % 12, (a + 9) % 12})
    chong.append([y, y + 543, f'{Z[a]} · {A[a]}{el}', label((a + 6) % 12), label(a)] + [label(x) for x in others])
# checks against the posters: 2567 (dragon) and 2570 (goat)
assert chong[2024 - 1950][3:] == [label(10), label(4), label(1), label(7)]
assert chong[2027 - 1950][3:] == [label(1), label(7), label(4), label(10)]

# compatibility: trine (san he) and six harmony (liu he) suit; clash, harm, break and punishment (xing) don't
TRINE = [{0, 4, 8}, {1, 5, 9}, {2, 6, 10}, {3, 7, 11}]
SIX = {0: 1, 1: 0, 2: 11, 11: 2, 3: 10, 10: 3, 4: 9, 9: 4, 5: 8, 8: 5, 6: 7, 7: 6}
XING = [{2, 5, 8}, {1, 7, 10}, {0, 3}]
SELF_XING = {4, 6, 9, 11}
compat = []
for a in range(12):
    tri = next(g for g in TRINE if a in g) - {a}
    xing = next((g for g in XING if a in g), set()) - {a}
    xs = [label(x) for x in sorted(xing)] + (['ตัวเองกับตัวเอง (ปีเดียวกัน)'] if a in SELF_XING else [])
    compat.append([label(a), ', '.join(label(x) for x in sorted(tri)), label(SIX[a]),
                   label((a + 6) % 12), label(HARM[a]), label(BREAK[a]), ', '.join(xs) or '-'])

# weekday lucky colours by taksa: from the birth-day planet go round the taksa ring, 8 roles
RING = ['อาทิตย์', 'จันทร์', 'อังคาร', 'พุธ', 'เสาร์', 'พฤหัสบดี', 'ราหู', 'ศุกร์']
PCOL = {'อาทิตย์': 'แดง', 'จันทร์': 'เหลือง ครีม', 'อังคาร': 'ชมพู', 'พุธ': 'เขียว', 'พฤหัสบดี': 'ส้ม แสด',
        'ศุกร์': 'ฟ้า น้ำเงิน', 'เสาร์': 'ม่วง', 'ราหู': 'เทา ดำ'}
ROLES = [('บริวาร', 'คนรอบข้าง ลูกน้อง คนในบ้าน'), ('อายุ', 'สุขภาพ อายุยืน'), ('เดช', 'อำนาจ บารมี ความกล้า'),
         ('ศรี', 'โชคลาภ เงินทอง เสน่ห์'), ('มูละ', 'ทรัพย์สิน หลักฐาน มรดก'), ('อุตสาหะ', 'ความขยัน การงาน'),
         ('มนตรี', 'ผู้ใหญ่อุปถัมภ์ คนช่วยเหลือ'), ('กาลกิณี', 'สิ่งไม่ดี ควรเลี่ยง')]
DAYS = [('วันอาทิตย์', 'อาทิตย์'), ('วันจันทร์', 'จันทร์'), ('วันอังคาร', 'อังคาร'), ('วันพุธ (กลางวัน)', 'พุธ'),
        ('วันพุธ (กลางคืน)', 'ราหู'), ('วันพฤหัสบดี', 'พฤหัสบดี'), ('วันศุกร์', 'ศุกร์'), ('วันเสาร์', 'เสาร์')]
colours = []
for day, planet in DAYS:
    i = RING.index(planet)
    colours.append([day] + [PCOL[RING[(i + k) % 8]] for k in range(8)])

# the five Chinese elements (wu xing), with the usual correspondences
EFIELDS = ['ธาตุ', 'ปี ค.ศ. ลงท้าย', 'ให้กำเนิด (เสริม)', 'ข่ม', 'ถูกข่มโดย', 'ได้รับการเสริมจาก', 'ความหมาย', 'นิสัยเด่น', 'จุดที่ควรระวัง',
           'งานที่เข้ากับธาตุ', 'สี', 'ทิศ', 'ฤดู', 'อวัยวะ (แพทย์แผนจีน)', 'รสชาติ', 'อารมณ์', 'ดาว', 'เลขประจำธาตุ']
ELEMS = [
    ['ไม้ (木)', '4, 5', 'ไฟ', 'ดิน', 'ทอง', 'น้ำ',
     'การเติบโต การเริ่มต้นใหม่ ความยืดหยุ่น เหมือนต้นไม้ที่แตกกิ่งขึ้นสู่แสง',
     'ใจกว้าง เมตตา มีอุดมการณ์ ชอบสร้างสรรค์และวางแผน อยากช่วยให้คนอื่นเติบโต',
     'ใจร้อนเมื่อถูกขัด ดื้อ รับงานเกินตัว หงุดหงิดง่ายเมื่อไม่ได้ก้าวหน้า',
     'การศึกษา ครู งานเขียน ศิลปะ ออกแบบ เกษตร ต้นไม้ สมุนไพร งานพัฒนาคนและองค์กร',
     'เขียว', 'ตะวันออก', 'ฤดูใบไม้ผลิ', 'ตับ ถุงน้ำดี ตา เส้นเอ็น', 'เปรี้ยว', 'โกรธ ↔ เมตตา', 'พฤหัสบดี', '3, 8'],
    ['ไฟ (火)', '6, 7', 'ดิน', 'ทอง', 'น้ำ', 'ไม้',
     'พลังงาน ความร้อนแรง ความสว่าง การแสดงออก เหมือนเปลวไฟที่ลุกโชน',
     'ร่าเริง กระตือรือร้น กล้าแสดงออก มีเสน่ห์ เป็นผู้นำ ชวนคนอื่นให้ฮึกเหิม',
     'วู่วาม หมดไฟเร็ว ใจร้อน ชอบเป็นจุดสนใจ อารมณ์ขึ้นลงเร็ว',
     'งานขาย การตลาด การแสดง สื่อ บันเทิง พูดในที่สาธารณะ ร้านอาหาร ไฟฟ้า พลังงาน',
     'แดง ชมพู ม่วง', 'ใต้', 'ฤดูร้อน', 'หัวใจ ลำไส้เล็ก ลิ้น หลอดเลือด', 'ขม', 'ดีใจมากเกิน ↔ ความสุข', 'อังคาร', '2, 7'],
    ['ดิน (土)', '8, 9', 'ทอง', 'น้ำ', 'ไม้', 'ไฟ',
     'ความมั่นคง ความหนักแน่น การรองรับ เหมือนผืนดินที่ให้ทุกอย่างงอกงาม',
     'ซื่อสัตย์ อดทน หนักแน่น ไว้ใจได้ ใส่ใจคนรอบข้าง เป็นตัวกลางประสาน',
     'คิดมาก กังวลเกิน ไม่ชอบความเปลี่ยนแปลง ช้า ยึดติดความเคยชิน',
     'อสังหาริมทรัพย์ ก่อสร้าง ที่ดิน เกษตร บริหารงานบุคคล งานบริการ งานดูแลคน ประกันภัย',
     'เหลือง น้ำตาล ส้มอิฐ', 'กลาง', 'ช่วงรอยต่อฤดู (ปลายฤดูร้อน)', 'ม้าม กระเพาะอาหาร ปาก กล้ามเนื้อ', 'หวาน', 'กังวล ↔ ความไว้ใจ', 'เสาร์', '5, 10'],
    ['ทอง (金)', '0, 1', 'น้ำ', 'ไม้', 'ไฟ', 'ดิน',
     'ความแข็งแกร่ง ความเด็ดขาด ความชัดเจน เหมือนโลหะที่ถูกหลอมจนคม',
     'มีวินัย ยุติธรรม ตัดสินใจเด็ดขาด รักษาคำพูด มีมาตรฐานสูง จัดระเบียบเก่ง',
     'แข็งกระด้าง ดื้อ วิจารณ์แรง เก็บความเศร้า ยอมรับความเห็นต่างยาก',
     'การเงิน ธนาคาร กฎหมาย ทหาร ตำรวจ วิศวกรรม เครื่องจักร โลหะ อัญมณี เทคโนโลยี',
     'ขาว เงิน ทอง เทา', 'ตะวันตก', 'ฤดูใบไม้ร่วง', 'ปอด ลำไส้ใหญ่ จมูก ผิวหนัง', 'เผ็ด', 'เศร้า ↔ ความถูกต้อง', 'ศุกร์', '4, 9'],
    ['น้ำ (水)', '2, 3', 'ไม้', 'ไฟ', 'ดิน', 'ทอง',
     'ปัญญา ความลื่นไหล การปรับตัว เหมือนน้ำที่ไหลไปตามทางและซึมลึกได้ทุกที่',
     'ฉลาด ช่างสังเกต เข้าใจคน ปรับตัวเก่ง มีไหวพริบ สื่อสารเก่ง มีจินตนาการ',
     'ขี้กลัว ลังเล เก็บตัว เปลี่ยนใจง่าย อ่อนไหว ไม่ค่อยบอกความรู้สึกจริง',
     'การค้า การเดินทาง ขนส่ง โลจิสติกส์ สื่อสาร ที่ปรึกษา วิจัย จิตวิทยา ธุรกิจเครื่องดื่ม ประมง',
     'ดำ น้ำเงิน กรมท่า', 'เหนือ', 'ฤดูหนาว', 'ไต กระเพาะปัสสาวะ หู กระดูก', 'เค็ม', 'กลัว ↔ ปัญญา', 'พุธ', '1, 6'],
]

ages = []
for y in range(1900, 2027):
    a, el = sign(y)
    ages.append([y, y + 543, Z[a], f'{A[a]}{el}'])

exp = ROOT / 'data' / 'sheet-export'
head = ['ค.ศ.', 'พ.ศ.', 'ปีนักษัตร · ธาตุ', 'ชง 100% (ตรงข้าม)', 'ชงร่วม 50% (ปีตัวเอง)', 'ชงร่วม 50%', 'ชงร่วม 50%']
(exp / 'chong.tsv').write_text('\n'.join('\t'.join(map(str, r)) for r in [head] + chong) + '\n', encoding='utf-8')
ahead = ['ปีเกิด ค.ศ.', 'ปีเกิด พ.ศ.', 'ปีนักษัตร', 'นักษัตรและธาตุ', 'อายุในปี 2026 (2569)', 'อายุในปี 2027 (2570)']
(exp / 'ages.tsv').write_text('\n'.join('\t'.join(map(str, r)) for r in [ahead] + [r + [2026 - r[0], 2027 - r[0]] for r in ages]) + '\n', encoding='utf-8')

chead = ['นักษัตร', 'ถูกโฉลก (สามประสาน)', 'คู่มิตร (หกประสาน)', 'ไม่ถูก: ชง (ตรงข้าม)', 'ไม่ถูก: ไห่', 'ไม่ถูก: ผั่ว', 'ไม่ถูก: เฮ้ง']
(exp / 'compat.tsv').write_text('\n'.join('\t'.join(r) for r in [chead] + compat) + '\n', encoding='utf-8')
khead = ['คนเกิด'] + [f'{r} ({m})' for r, m in ROLES]
(exp / 'colours.tsv').write_text('\n'.join('\t'.join(r) for r in [khead] + colours) + '\n', encoding='utf-8')

(exp / 'elements.tsv').write_text('\n'.join('\t'.join(r) for r in [EFIELDS] + ELEMS) + '\n', encoding='utf-8')

# tarot meanings (78 cards each), written by hand in data/tarot-upright.txt and data/tarot-reversed.txt
TFIELDS = ['ชุด', 'ไพ่', 'ชื่ออังกฤษ', 'คำสำคัญ', 'ความหมายกลับหัว', 'ความรัก', 'การงาน', 'อาชีพ', 'การเงิน', 'สุขภาพและจิตใจ', 'คำแนะนำ']
UFIELDS = ['ชุด', 'ไพ่', 'ชื่ออังกฤษ', 'คำสำคัญ', 'ความหมายหัวตั้ง', 'ความรัก', 'การงาน', 'อาชีพ', 'การเงิน', 'สุขภาพและจิตใจ', 'คำแนะนำ']


def load_tarot(name, fields):
    rows, suit = [], None
    for line in (ROOT / 'data' / f'tarot-{name}.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('#'):
            suit = line[1:].strip()
        elif line.strip():
            row = [suit] + [x.strip() for x in line.split('|')]
            assert len(row) == len(fields) and all(row), line
            rows.append(row)
    assert len(rows) == 78 and len({r[2] for r in rows}) == 78, (name, len(rows))
    (exp / f'tarot-{name}.tsv').write_text('\n'.join('\t'.join(r) for r in [fields] + rows) + '\n', encoding='utf-8')
    return rows


tarot = load_tarot('reversed', TFIELDS)
upright = load_tarot('upright', UFIELDS)
assert [r[:3] for r in upright] == [r[:3] for r in tarot]

tpl = (ROOT / 'tools' / 'tables-template.html').read_text(encoding='utf-8')
data = json.dumps({'chong': chong, 'ages': ages, 'compat': compat, 'colours': colours, 'roles': ROLES, 'efields': EFIELDS, 'elems': ELEMS, 'tfields': TFIELDS, 'tarot': tarot, 'ufields': UFIELDS, 'upright': upright}, ensure_ascii=False, separators=(',', ':'))
assert tpl.count('/*DATA*/') == 1
(ROOT / 'tables.html').write_text(tpl.replace('/*DATA*/', data), encoding='utf-8')
print(f'{len(chong)} clash years ({chong[0][0]}-{chong[-1][0]}), {len(ages)} birth years, {len(compat)} signs, {len(colours)} birth days, {len(ELEMS)} elements, {len(upright)} upright and {len(tarot)} reversed tarot cards; wrote tables.html')
