"""Build index.html from data/ (42 decks) and tools/template.html.

Usage: python3 tools/build.py   (run from the repo root)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
sys.path.insert(0, str(ROOT / "tools"))
from keywords import parse as parse_keywords, notes as keyword_notes  # noqa: E402

FIELDS = ["id", "category", "name_th", "name_en", "keywords", "meaning", "image_concept"]
# label, id prefix, Thai name, English name, source file, show category on the card face
DECKS = [
    ("US-TH", "USTH", "คนไทยในอเมริกา", "Thai Life in America", "us-th-keywords-source.txt", False),
    ("Appearance", "LOOK", "รูปลักษณ์หน้าตา", "Appearance", "appearance-draft01.txt", False),
    ("Health", "HLTH", "สุขภาพและโรคภัย", "Health & Illness", "health-draft01.txt", False),
    ("Occupations", "WORK", "ชื่ออาชีพบนโลก", "Occupations of the World", "occupations-draft01.txt", False),
    ("Traits", "MIND", "นิสัยความคิดของคน", "Human Traits & Mindsets", "traits-draft01.txt", False),
    ("US States", "STAT", "รัฐในอเมริกา", "US States", "us-states-draft01.txt", True),
    ("Countries", "CTRY", "ประเทศทั่วโลก", "Countries of the World", "countries-draft01.txt", True),
    ("Thai Provinces", "PROV", "จังหวัดในไทย", "Thai Provinces", "thai-provinces-draft01.txt", True),
    ("Prognosis", "PROG", "อาการและแนวโน้มสุขภาพ", "Health Outlook & Prognosis", "prognosis-draft01.txt", False),
    ("Sacred World", "SACR", "สิ่งศักดิ์สิทธิ์ทั่วโลก", "Sacred Figures & Places of the World", "sacred-world-draft01.txt", False),
    ("Karma", "KARM", "วิบากกรรม", "Karma Across Lifetimes", "karma-draft01.txt", False),
    ("Sacred Thailand", "THSC", "สิ่งศักดิ์สิทธิ์ในไทย", "Sacred Figures & Places of Thailand", "sacred-thailand-draft01.txt", False),
    ("Karma Remedy", "REME", "วิธีแก้กรรม", "Ways to Ease Karma", "karma-remedy-draft01.txt", False),
    ("Love", "LOVE", "ความรักและความสัมพันธ์", "Love & Relationships", "love-draft01.txt", False),
    ("Workplace", "JOBS", "เรื่องในที่ทำงาน", "Work & Career", "workplace-draft01.txt", False),
    ("Visa & Abroad", "VISA", "สัญชาติ วีซ่า และต่างประเทศ", "Visas, Status & Life Abroad", "visa-abroad-draft01.txt", False),
    ("Housing", "HOME", "ที่อยู่อาศัย", "Home & Housing", "housing-draft01.txt", False),
    ("Study", "STDY", "การเรียน", "Study & Education", "study-draft01.txt", False),
    ("Guidance", "GUID", "การแนะแนวชีวิต", "Life Guidance", "guidance-draft01.txt", False),
    ("Timing", "TIME", "ไพ่บอกเวลา", "Timing", "timing-draft01.txt", False),
    ("Numbers", "NUMB", "ตัวเลข 0–999", "Numbers 0–999", "numbers-draft01.txt", False),
    ("Zodiac", "ZODI", "ปีนักษัตรและธาตุจีน", "Chinese Zodiac & Elements", "zodiac-draft01.txt", False),
    ("Daily Life", "DALY", "ปัญหาอุปสรรคในชีวิตประจำวัน", "Everyday Ups & Downs", "daily-draft01.txt", False),
    ("Caution", "WARN", "สิ่งที่ต้องระวังในชีวิต", "Cautions & Misfortunes", "caution-draft01.txt", False),
    ("Investment", "INVT", "การลงทุน", "Investment", "investment-draft01.txt", False),
    ("Car", "CARS", "ซื้อรถยนต์", "Buying a Car", "car-draft01.txt", False),
    ("Face & Surgery", "FACE", "โหงวเฮ้งและศัลยกรรม", "Face Reading & Cosmetic Surgery", "face-draft01.txt", False),
    ("Answers", "ANSR", "คำตอบฟันธง", "Straight Answers", "answers-draft01.txt", False),
    ("Places", "PLAC", "สถานที่ในชีวิตประจำวัน", "Everyday Places", "places-draft01.txt", False),
    ("Christian", "CHRS", "ความเชื่อคริสต์และนักบุญ", "Christian Faith & Saints", "christian-draft01.txt", False),
    ("Islam", "ISLM", "ความเชื่ออิสลามและบุคคลสำคัญ", "Islamic Faith & Key Figures", "islam-draft01.txt", False),
    ("Auspicious", "RERK", "ฤกษ์ยามต่างๆ", "Auspicious Times", "auspicious-draft01.txt", False),
    ("Finance", "FINC", "การเงินและทรัพย์สิน", "Money & Assets", "finance-draft01.txt", False),
    ("Omens", "OMEN", "ลางบอกเหตุ", "Omens & Dreams", "omens-draft01.txt", False),
    ("Initials", "INIT", "ทายชื่อและอักษรย่อ", "Names & Initials", "initials-draft01.txt", False),
    ("Tarot", "TARO", "ไพ่ทาโรต์", "Tarot", "tarot", False),
    ("Hindu", "HIND", "พราหมณ์ฮินดูและองค์เทพ", "Hindu Deities & Beliefs", "hindu-draft01.txt", False),
    ("Siam Court", "SIAM", "ศาสตร์ราชสำนักสยาม", "Siamese Court Traditions", "siam-court-draft01.txt", False),
    ("Vedic", "VEDA", "โหราศาสตร์พระเวท", "Vedic Astrology", "vedic-draft01.txt", False),
    ("Bazi & Qimen", "BAZI", "ปาจื้อและฉีเหมิน", "Bazi & Qi Men", "bazi-qimen-draft01.txt", False),
    ("Korean", "KORE", "ดวงเกาหลี", "Korean Fortune", "korean-draft01.txt", False),
    ("Japanese", "JAPN", "ศาสตร์ความเชื่อญี่ปุ่น", "Japanese Beliefs & Fortune", "japanese-draft01.txt", False),
]

# colour group of each deck button, from RigaRada's circled screenshot (My deck, 3 Dec 23:03)
GROUP = {
    1: {"USTH", "VISA"},
    2: {"LOOK", "MIND", "FACE"},
    3: {"HLTH", "PROG"},
    4: {"WORK", "JOBS", "HOME", "STDY", "CARS"},
    5: {"STAT", "CTRY", "PROV", "SACR", "THSC", "PLAC"},
    6: {"KARM", "REME", "CHRS", "ISLM", "OMEN", "TARO", "HIND", "SIAM"},
    7: {"LOVE"},
    8: {"GUID", "DALY", "WARN", "ANSR"},
    9: {"TIME", "NUMB", "ZODI", "RERK", "INIT", "VEDA", "BAZI", "KORE", "JAPN"},
    10: {"INVT", "FINC"},
}
GROUP_OF = {p: g for g, ps in GROUP.items() for p in ps}
assert len(GROUP_OF) == sum(map(len, GROUP.values()))
# decks that get a category dropdown (every card, or one category at a time)
CAT_PICK = {"USTH", "SACR", "KARM", "THSC", "REME", "LOVE", "JOBS", "VISA", "HOME", "STDY", "LOOK", "MIND", "GUID", "TIME", "NUMB", "ZODI", "DALY", "WARN", "INVT", "CARS", "FACE", "ANSR", "PLAC", "CHRS", "ISLM", "RERK", "FINC", "OMEN", "INIT", "TARO", "HIND", "SIAM", "VEDA", "BAZI", "KORE", "JAPN"}
# decks whose one-line description (the meaning field) is printed on the card face
SHOW_DESC = {"SACR", "CHRS", "ISLM", "OMEN", "RERK", "INIT", "HIND", "SIAM", "VEDA", "BAZI", "KORE", "JAPN"}
# a short note shown under the deck name
DECK_NOTE = {
    "HIND": "ไพ่ความเชื่อเรื่ององค์เทพและการขอพร รายละเอียดอาจต่างกันในแต่ละสายและแต่ละวัด",
    "SIAM": "รวมขนบ พิธี และตำราโบราณของราชสำนักสยาม แต่ละตำราอาจต่างกัน",
    "VEDA": "ใช้ไพ่แทนการผูกดวงแบบอินเดีย เป็นข้อคิด ไม่ใช่คำทำนายที่แน่นอน",
    "BAZI": "ชื่อเรียกใช้สำเนียงจีนที่นิยมในไทย แต่ละสำนักอาจตีความต่างกัน",
    "KORE": "รวมความเชื่อเรื่องดวงของเกาหลี ทั้งซาจู ความฝัน และตำนาน",
    "JAPN": "รวมความเชื่อญี่ปุ่น ทั้งศาลเจ้า โอมิคุจิ โยไค และวันดีร้าย แต่ละท้องถิ่นอาจต่างกัน",
    "CHRS": "ไพ่ความรู้และข้อคิดจากความเชื่อคริสต์ รายละเอียดอาจต่างกันในแต่ละนิกาย",
    "ISLM": "ไพ่ความรู้และข้อคิดจากความเชื่ออิสลาม ไม่ใช่ไพ่ทำนาย รายละเอียดอาจต่างกันในแต่ละสำนัก",
    "RERK": "รวมความเชื่อเรื่องฤกษ์ยาม แต่ละตำราอาจต่างกัน ใช้ประกอบการตัดสินใจ",
    "FINC": "ไพ่สำหรับดูดวง ไม่ใช่คำแนะนำทางการเงิน",
    "INIT": "ใช้ทายชื่อจริง ชื่อเล่น หรือนามสกุล ทั้งไทยและอังกฤษ ตัวสุดท้ายนับพยัญชนะที่ออกเสียง ไม่นับตัวการันต์",
    "TARO": "ไพ่ทาโรต์ 78 ใบ แตะไพ่ที่เปิดแล้วเพื่อดูความหมายทั้งหัวตั้งและกลับหัว",
    "OMEN": "รวมความเชื่อเรื่องลางและความฝัน ไม่ใช่คำทำนายที่แน่นอน ถ้ามีอาการผิดปกติควรพบแพทย์",
    "INVT": "ไพ่สำหรับดูดวง ไม่ใช่คำแนะนำการลงทุน ก่อนลงเงินจริงควรศึกษาข้อมูลและปรึกษาผู้เชี่ยวชาญ",
    "FACE": "ไพ่สำหรับดูดวง ไม่ใช่คำแนะนำทางการแพทย์ ก่อนทำศัลยกรรมควรปรึกษาแพทย์ที่มีใบอนุญาต",
}
# decks whose category is the opening phrase of every card name; the page colours that phrase differently
LEAD_CAT = {"GUID"}


def load_txt(path, prefix):
    cards, cat = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            cat = line[1:].strip()
            continue
        parts = line.split("|")
        assert len(parts) == 5, (path.name, line)
        cards.append(dict(zip(FIELDS, [f"{prefix}-{len(cards) + 1:03d}", cat, *parts])))
    return cards


# tarot: one card per tarot card, carrying both the upright and the reversed reading (shown on tap)
UP_LABELS = ["คำสำคัญ", "ความหมาย", "ความรัก", "การงาน", "อาชีพ", "การเงิน", "สุขภาพและจิตใจ", "คำแนะนำ"]
REV_LABELS = ["คำสำคัญ", "ความหมาย", "ความรัก", "การงาน", "อาชีพ", "การเงิน", "สุขภาพและจิตใจ", "คำแนะนำ"]


def read_tarot(name, n):
    rows, suit = [], None
    for line in (DATA / f"tarot-{name}.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            suit = line[1:].strip()
        elif line.strip():
            parts = [x.strip() for x in line.split("|")]
            assert len(parts) == n and all(parts), line
            rows.append((suit, parts))
    assert len(rows) == 78, name
    return rows


def load_tarot(prefix):
    up, rev = read_tarot("upright", 10), read_tarot("reversed", 10)
    cards = []
    for (suit, u), (rsuit, r) in zip(up, rev):
        assert suit == rsuit and u[:2] == r[:2], (u[:2], r[:2])
        cards.append({
            "id": f"{prefix}-{len(cards) + 1:03d}", "category": suit, "name_th": u[0], "name_en": u[1],
            "keywords": ",".join(u[2].split()), "meaning": u[3], "image_concept": "กลับหัว: " + r[3],
            "up": [[k, v] for k, v in zip(UP_LABELS, u[2:])], "rev": [[k, v] for k, v in zip(REV_LABELS, r[2:])],
        })
    return cards


decks = []
for label, prefix, th, en, src, show_cat in DECKS:
    path = DATA / src
    if src == "us-th-keywords-source.txt":
        cards, dups = parse_keywords(path)
        (DATA / "us-th-keywords-notes.md").write_text(keyword_notes(cards, dups), encoding="utf-8")
    elif src == "tarot":
        cards = load_tarot(prefix)
    else:
        cards = load_txt(path, prefix)
    for c in cards:
        c["keywords"] = [k.strip() for k in c["keywords"].split(",") if k.strip()]
    ids = [c["id"] for c in cards]
    names = [c["name_th"] for c in cards]
    assert cards and len(set(ids)) == len(ids), label
    assert len(set(names)) == len(names), (label, sorted({n for n in names if names.count(n) > 1}))
    deck = {"label": label, "th": th, "en": en, "showCat": show_cat, "cards": cards}
    if prefix in CAT_PICK:
        deck["catPick"] = True
    if prefix in DECK_NOTE:
        deck["note"] = DECK_NOTE[prefix]
    if prefix in SHOW_DESC:
        deck["showDesc"] = True
    deck["group"] = GROUP_OF[prefix]
    if prefix in LEAD_CAT:
        deck["leadCat"] = True
    decks.append(deck)
    print(f"{label}: {len(cards)} cards, {len({c['category'] for c in cards})} categories")

# one TSV per deck for the main Google Sheet (columns A-G), pulled in with IMPORTDATA
EXPORT = DATA / "sheet-export"
EXPORT.mkdir(exist_ok=True)
for (label, prefix, *_), d in zip(DECKS, decks):
    rows = ["\t".join([c["id"], c["category"] or "", c["name_th"], c["name_en"] or "", ",".join(c["keywords"]), c.get("meaning") or "", c.get("image_concept") or ""]) for c in d["cards"]]
    assert not any("\t" in v for c in d["cards"] for v in (c["name_th"], c["name_en"] or "", c["category"] or ""))
    (EXPORT / f"{prefix.lower()}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")

js = json.dumps(decks, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
tpl = (ROOT / "tools/template.html").read_text(encoding="utf-8")
assert tpl.count("/*DECKS*/") == 1
(ROOT / "index.html").write_text(tpl.replace("/*DECKS*/", js), encoding="utf-8")
print("wrote index.html")
