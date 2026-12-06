# [pic: khoi] p2-6 vietnamese text & teencode normalization (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import re
import unicodedata
from dataclasses import dataclass, field

# whole-word teencode / abbreviation -> canonical Vietnamese
TEENCODE: dict[str, str] = {
    # Thời gian & Ngày tháng
    "hnay": "hôm nay", "hn": "hôm nay", "hqua": "hôm qua", "hq": "hôm qua", "nmai": "ngày mai", "mốt": "ngày mốt",
    "t2": "thứ 2", "t3": "thứ 3", "t4": "thứ 4", "t5": "thứ 5", "t6": "thứ 6", "t7": "thứ 7", "cn": "chủ nhật",
    "ct": "cuối tuần", "ctuan": "cuối tuần", "bủi": "buổi", "bui": "buổi", "ság": "sáng", "sag": "sáng",
    "trc": "trước", "tgian": "thời gian", "tg": "thời gian", "h": "giờ", "g": "giờ", "p": "phút", "ph": "phút",

    # Công việc, Học tập & Sự kiện
    "dl": "deadline", "bt": "bài tập", "btvn": "bài tập về nhà", "kt": "kiểm tra", "ktra": "kiểm tra",
    "cv": "công việc", "cviec": "công việc", "kh": "kế hoạch", "nc": "nói chuyện", "cf": "cà phê", "cafe": "cà phê",
    "sn": "sinh nhật", "snhat": "sinh nhật", "dh": "đi học", "đl": "đi làm",
    "pv": "phỏng vấn", "bv": "bệnh viện", "bs": "bác sĩ",

    # Phủ định, Khẳng định & Trạng thái
    "ko": "không", "k": "không", "hok": "không", "hong": "không", "hông": "không", "khong": "không", "hem": "không",
    "dc": "được", "đc": "được", "duoc": "được", "dk": "được", "r": "rồi", "ồi": "rồi", "òi": "rồi", "roi": "rồi",
    "ch": "chưa", "cbi": "chuẩn bị", "xog": "xong", "okela": "ok", "oke": "ok",

    # Đại từ nhân xưng
    "tui": "tôi", "tớ": "tôi", "ta": "tôi", "chế": "tôi", "tau": "tôi", "tao": "tôi", "t": "tôi",
    "mk": "mình", "mjk": "mình", "m": "mình", "b": "bạn", "bn": "bạn", "ng": "người", "ngta": "người ta",
    "mn": "mọi người", "mng": "mọi người", "ace": "anh chị em", "ny": "người yêu", "gd": "gia đình", "gđ": "gia đình",

    # Giới từ, Từ nối & Từ phổ biến khác
    "vs": "với", "voi": "với", "v": "vậy", "z": "vậy", "ntn": "như thế nào", "s": "sao",
    "bik": "biết", "wa": "quá", "thik": "thích", "thjk": "thích", "cx": "cũng", "cug": "cũng",
    "nhìu": "nhiều", "nhiu": "nhiều", "lun": "luôn", "luon": "luôn", "nua": "nữa", "nha": "nhé", "nhe": "nhé",
    "pls": "please", "plz": "please", "tks": "thanks", "thx": "thanks",
}

# non-diacritic phrase -> diacritic phrase (longest keys applied first)
RESTORE_PHRASES: dict[str, str] = {
    "sap xep": "sắp xếp", "xep lich": "xếp lịch", "xep cho": "xếp cho", "xep": "xếp",
    "lich": "lịch", "tieng": "tiếng", "gio": "giờ", "phut": "phút",
    "do an": "đồ án", "bai tap": "bài tập", "hoc bai": "học bài", "on thi": "ôn thi",
    "lam": "làm", "bai": "bài", "hoc": "học", "doc sach": "đọc sách", "hom nay": "hôm nay", "ngay mai": "ngày mai", "ngay kia": "ngày kia",
    "sang mai": "sáng ngày mai", "sáng mai": "sáng ngày mai",
    "tuan nay": "tuần này", "tuan sau": "tuần sau", "cuoi tuan": "cuối tuần",
    "thang sau": "tháng sau", "cuoi thang": "cuối tháng", "chu nhat": "chủ nhật",
    "thu hai": "thứ hai", "thu ba": "thứ ba", "thu tu": "thứ tư", "thu nam": "thứ năm",
    "thu sau": "thứ sáu", "thu bay": "thứ bảy",
    "buoi sang": "buổi sáng", "buoi chieu": "buổi chiều", "buoi toi": "buổi tối",
    "nhe": "nhé", "giup": "giúp", "minh": "mình", "xoa": "xóa", "huy": "hủy",
    "giup m": "giúp mình", "cho m": "cho mình", "vao": "vào",
    "doi": "dời", "chuyen": "chuyển", "quan trong": "quan trọng", "gap": "gấp",
    "nop": "nộp", "hop": "họp",
}

# unaccented "cho toi" / "giup toi" mean "for me" unless a day or a clock time follows ("cho toi mai" = tomorrow evening)
_TOI_AS_ME = re.compile(
    r"\b(cho|giup|giúp)\s+toi\b"
    r"(?!\s+(?:mai|nay|mốt|mot\b|thu\b|thứ|chu nhat|chủ nhật|cn\b|t[2-7]\b|ngay|ngày|hom|hôm|cuoi|cuối"
    r"|\d{1,2}\s*(?:h|giờ|gio\b|:|/)))",
    re.IGNORECASE,
)

PROFANITY = {"dm", "đm", "dmm", "đmm", "vcl", "vl", "clm", "đéo", "deo", "cút", "đụ", "lồn", "cặc", "shit", "fuck"}

_ALLOWED = re.compile(r"[^\w\s.,:;!?/()%+\-–'\[\]]", re.UNICODE)
_EMOJI_SYMBOLS = re.compile("[\U0001F000-\U0001FAFF☀-➿️]")
_REPEAT = re.compile(r"(.)\1{2,}")  # "xếpppp" -> "xếpp"


@dataclass
class NormalizedText:
    text: str
    original: str
    profanity_found: bool = False
    changes: list[str] = field(default_factory=list)


_AMBIGUOUS_ENGLISH_TOKENS = {"gap", "hop", "lam", "vs", "bai", "hoc"}


def _has_vietnamese_context(text: str) -> bool:
    """avoid rewriting common English words like 'gap' or 'vs' in pure English sentences."""
    if any(ord(ch) > 127 for ch in text):
        return True
    tokens = {tok.lower() for tok in re.findall(r"[a-zA-Z]+", text)}
    viet_markers = {
        "xep", "lich", "sap", "tieng", "gio", "phut", "ngay", "tuan", "thu",
        "buoi", "minh", "giup", "khong", "duoc", "hnay", "hqua", "trc",
        "hom", "mai", "nhe", "voi", "ko", "dc", "doi", "chuyen", "xoa", "huy",
    }
    if tokens & viet_markers:
        return True
    return bool(re.search(r"\b(?:hoc bai|lam bai|lam do an|hop nhom|cho toi)\b", text, re.IGNORECASE))


def _word_sub(text: str, mapping: dict[str, str], changes: list[str], tag: str) -> str:
    """replace whole words/phrases (case-insensitive), longest keys first, recording each change."""
    allow_ambiguous = _has_vietnamese_context(text)
    for key in sorted(mapping, key=len, reverse=True):
        if not allow_ambiguous and key in _AMBIGUOUS_ENGLISH_TOKENS:
            continue
        value = mapping[key]
        if key == value:
            continue
        pattern = re.compile(rf"(?<![\w]){re.escape(key)}(?![\w])", re.IGNORECASE)
        if key == "k":
            if not allow_ambiguous:
                continue
            replaced_count = 0

            def _replace_k(match: re.Match[str]) -> str:
                nonlocal replaced_count
                prefix = text[: match.start()].rstrip()
                if prefix and prefix[-1].isdigit():
                    return match.group(0)
                replaced_count += 1
                return value

            new_text = pattern.sub(_replace_k, text)
            n = replaced_count
        else:
            new_text, n = pattern.subn(value, text)
        if n:
            changes.append(f"{tag}:{key}->{value}")
            text = new_text
    return text


def normalize_text(raw: str) -> NormalizedText:
    """
    input: raw (str) user prompt, possibly without diacritics, teencode, emoji or profanity.
    core logic: NFC -> drop emoji/unsupported symbols -> squeeze repeated letters -> remove profanity ->
                restore diacritics for known scheduling phrases -> teencode dictionary -> collapse spaces.
    output: NormalizedText(text, original, profanity_found, changes). Never raises.
    typical flow: "xep lich 3 tieng lam do an ko buoi toi nhe" -> "xếp lịch 3 tiếng làm đồ án không buổi tối nhé".
    """
    changes: list[str] = []
    text = unicodedata.normalize("NFC", raw or "")
    stripped = _ALLOWED.sub(" ", _EMOJI_SYMBOLS.sub(" ", text))
    if stripped != text:
        changes.append("special_chars_removed")
    text = _REPEAT.sub(r"\1\1", stripped)

    profanity = False
    kept: list[str] = []
    for word in text.split():
        if word.lower().strip(".,!?") in PROFANITY:
            profanity = True
            continue
        kept.append(word)
    if profanity:
        changes.append("profanity_removed")
    text = " ".join(kept)

    text = _word_sub(text, RESTORE_PHRASES, changes, "diacritics")
    text = _word_sub(text, TEENCODE, changes, "teencode")
    text, replaced = _TOI_AS_ME.subn(r"\1 tôi", text)
    if replaced:
        changes.append("diacritics:toi->tôi")
    text = re.sub(r"\s+", " ", text).strip()
    return NormalizedText(text=text, original=raw, profanity_found=profanity, changes=changes)
