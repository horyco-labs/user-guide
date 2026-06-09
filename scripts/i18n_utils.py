"""Shared i18n utilities for horyco-user-guide translation pipeline."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY_PATH = Path(__file__).resolve().parent / "i18n" / "glossary.json"
LOCALES = ("ru", "uz", "tr")
SKIP_FILES = {"index.mdx", "changelog.mdx"}

EN_OPENERS = (
    "By the end of this page",
    "This page walks",
    "This page shows",
    "This page tracks",
    "Horyco has two",
    "Horyco ships",
    "Your menu is the heart",
    "Playbooks are end-to-end",
    "Before you dive",
    "Before any of this works",
    "Two POS tabs",
    "Not everyone on your team",
    "An opinionated",
    "After you log in",
    "The dashboard is the first",
    "Getting to the payment screen",
    "From an open order on the POS",
)

# High-signal English function words — many hits = scaffold/English body
EN_STOPWORDS_RE = re.compile(
    r"\b(the|and|you|your|this|from|with|when|what|how|before|after|which|where|will|should|every|their|these|those|into|about)\b",
    re.I,
)

FRONTMATTER = re.compile(r"^---\n([\s\S]*?)\n---\n", re.MULTILINE)
ANCHOR_HASH = re.compile(r"#([\w-]+)")

PROTECT_BASE = [
    "Horyco",
    "Payments",
    "Payment",
    "Payme",
    "Click",
    "Uzcard",
    "Humo",
    "Uzum",
    "Soliq",
    "OFD",
    "KDS",
    "Z report",
    "X report",
    "EPS",
    "NOT A FISCAL RECEIPT",
    "DEMO — NOT A FISCAL RECEIPT",
    "uzbek_national",
    "ChatGPT",
    "Claude",
    "Geist",
    "Mintlify",
    "TestFlight",
    "AirPrint",
    "ESC/POS",
    "Bluetooth",
    "Wi‑Fi",
    "Wi-Fi",
    "macOS",
    "iPad",
    "iOS",
    "Android",
    "Windows",
    "Telegram",
    "WhatsApp",
    "LinkedIn",
    "Instagram",
    "Ctrl+K",
    "⌘K",
    "Ctrl+F",
    "Cmd+F",
    "Check history",
    "Overview",
    "Uzbek national",
]

UI_LABELS: dict[str, dict[str, str]] = {
    "ru": {
        "Dashboard": "Панель управления",
        "Settings": "Настройки",
        "Integrations": "Интеграции",
        "Modules": "Модули",
        "Menu": "Меню",
        "Staff": "Персонал",
        "Branches": "Филиалы",
        "Orders": "Заказы",
        "Customers": "Клиенты",
        "Finance": "Финансы",
        "Inventory": "Склад",
        "Analytics": "Аналитика",
        "Overview": "Обзор",
        "Subscription": "Подписка",
        "Home": "Главная",
        "Tables": "Столы",
        "Kitchen": "Кухня",
        "Charge": "Оплатить",
        "Check history": "История чеков",
    },
    "uz": {
        "Dashboard": "Boshqaruv paneli",
        "Settings": "Sozlamalar",
        "Integrations": "Integratsiyalar",
        "Menu": "Menyu",
        "Staff": "Xodimlar",
        "Branches": "Filiallar",
        "Orders": "Buyurtmalar",
        "Customers": "Mijozlar",
        "Finance": "Moliya",
        "Inventory": "Ombor",
        "Analytics": "Analitika",
        "Overview": "Umumiy ko'rinish",
        "Home": "Asosiy",
        "Tables": "Stollar",
        "Kitchen": "Oshxona",
        "Charge": "To'lash",
        "Check history": "Cheklar tarixi",
    },
    "tr": {
        "Dashboard": "Kontrol paneli",
        "Settings": "Ayarlar",
        "Integrations": "Entegrasyonlar",
        "Menu": "Menü",
        "Staff": "Personel",
        "Branches": "Şubeler",
        "Orders": "Siparişler",
        "Customers": "Müşteriler",
        "Finance": "Finans",
        "Inventory": "Envanter",
        "Analytics": "Analitik",
        "Overview": "Genel bakış",
        "Home": "Ana sayfa",
        "Tables": "Masalar",
        "Kitchen": "Mutfak",
        "Charge": "Ödeme al",
        "Check history": "Fiş geçmişi",
        "Payments": "Ödemeler",
        "Payment": "Ödeme",
    },
}


def load_glossary() -> dict:
    if GLOSSARY_PATH.exists():
        return json.loads(GLOSSARY_PATH.read_text(encoding="utf-8"))
    return {"forbidden": {}, "terms": {}}


def list_en_mdx() -> list[str]:
    files: list[str] = []
    for p in sorted(ROOT.rglob("*.mdx")):
        parts = p.relative_to(ROOT).parts
        if any(x in parts for x in ("ru", "uz", "tr", "node_modules", "scripts")):
            continue
        files.append(p.relative_to(ROOT).as_posix())
    return files


def split_frontmatter(content: str) -> tuple[str, str, str]:
    m = FRONTMATTER.match(content)
    if not m:
        return "", "", content
    return content[: m.start()], m.group(1), content[m.end() :]


def english_opener_count(body: str) -> int:
    return sum(1 for marker in EN_OPENERS if marker in body)


def english_stopword_count(body: str) -> int:
    return len(EN_STOPWORDS_RE.findall(body))


def locale_char_score(body: str, lang: str) -> float:
    if not body.strip():
        return 1.0
    if lang == "ru":
        cyr = len(re.findall(r"[\u0400-\u04FF]", body))
        return cyr / max(len(body), 1)
    if lang == "tr":
        tr_chars = len(re.findall(r"[ğüşöçıİĞÜŞÖÇ]", body, re.I))
        return tr_chars / max(len(body), 1)
    if lang == "uz":
        uz_chars = len(re.findall(r"[oʻgʻʻOʻGʻ]", body)) + len(
            re.findall(
                r"\b(qilish|qilish|bo'lish|uchun|bilan|yoki|va|menyu|buyurtma|to'lov)\b",
                body,
                re.I,
            )
        )
        return uz_chars / max(len(body), 1)
    return 0.0


def is_translated(content: str, lang: str) -> bool:
    """Strict check: English scaffold copies must never pass as translated."""
    _, fm, body = split_frontmatter(content)
    if not body.strip():
        return True
    if english_opener_count(body) > 0:
        return False
    if english_stopword_count(body) > 12:
        return False
    score = locale_char_score(body, lang)
    if lang == "ru":
        cyr = len(re.findall(r"[\u0400-\u04FF]", body))
        return cyr > 200 and score > 0.06
    if lang == "tr":
        tr_chars = len(re.findall(r"[ğüşöçıİĞÜŞÖÇ]", body, re.I))
        return tr_chars > 8 and english_stopword_count(body) < 8
    if lang == "uz":
        latin_uz = len(re.findall(r"[oʻgʻʻ]", body))
        uz_tokens = len(
            re.findall(
                r"\b(buyurtma|to'lov|smena|mijoz|oshxona|filial|chek|naqd|karta|menyu|qabul|yuborish|sozlash)\b",
                body,
                re.I,
            )
        )
        return (latin_uz > 3 or uz_tokens > 6) and english_stopword_count(body) < 10
    return False


VIOLATION_PATTERNS: dict[str, list[str]] = {
    "ru": [
        "Paymeнц",
        "Зарядить",
        "огненные блюда",
        "Узбекский гражданин",
        "Самоуверенн",
        "| Заряд |",
        "**Заряд**",
    ],
    "uz": ["Zarj", "yong'in"],
    "tr": ["#two- Different"],
}


def find_violations(content: str, lang: str | None = None) -> list[str]:
    glossary = load_glossary()
    hits: list[str] = []
    for bad, fix in glossary.get("forbidden", {}).items():
        if bad in content:
            if lang and "all" not in fix and lang not in fix:
                continue
            hits.append(bad)
    if lang:
        for pattern in VIOLATION_PATTERNS.get(lang, []):
            if pattern in content:
                hits.append(pattern)
    return hits


def apply_glossary(text: str, lang: str) -> str:
    glossary = load_glossary()
    for bad, fix in glossary.get("forbidden", {}).items():
        replacement = fix.get("all") or fix.get(lang)
        if replacement:
            text = text.replace(bad, replacement)
    terms = glossary.get("terms", {})
    for en, locs in sorted(terms.items(), key=lambda x: -len(x[0])):
        localized = locs.get(lang)
        if not localized:
            continue
        text = re.sub(rf"\*\*{re.escape(en)}\*\*", f"**{localized}**", text)
        text = re.sub(rf"\b{re.escape(en)}\b", localized, text)
    return text


def apply_ui_labels(text: str, lang: str) -> str:
    labels = UI_LABELS.get(lang, {})
    for en, localized in sorted(labels.items(), key=lambda x: -len(x[0])):
        text = re.sub(rf"\*\*{re.escape(en)}\*\*", f"**{localized}**", text)
        text = re.sub(rf"→\s*{re.escape(en)}\b", f"→ {localized}", text)
        text = re.sub(rf"\*\*{re.escape(en)} →", f"**{localized} →", text)
    return text


def protect_special(text: str) -> tuple[str, list[tuple[str, str]]]:
    replacements: list[tuple[str, str]] = []
    idx = 0

    def stash(original: str) -> str:
        nonlocal idx
        token = f"⟦T{idx}⟧"
        idx += 1
        replacements.append((token, original))
        return token

    for m in ANCHOR_HASH.finditer(text):
        if m.group(0).startswith("#"):
            pass
    # Protect hash anchors in links
    text = re.sub(
        r"(#)([\w-]+)",
        lambda m: stash(m.group(0)),
        text,
    )

    protect_list = sorted(set(PROTECT_BASE), key=len, reverse=True)
    for term in protect_list:
        if term in text:
            text = text.replace(term, stash(term))
    return text, replacements


def unprotect_special(text: str, replacements: list[tuple[str, str]]) -> str:
    for token, original in replacements:
        text = text.replace(token, original)
    return text


def section_of(rel: str) -> str:
    if rel.startswith("getting-started/"):
        return "getting-started"
    if rel.startswith("admin/"):
        return "admin"
    if rel.startswith("pos/"):
        return "pos"
    if rel.startswith("hardware/"):
        return "hardware"
    if rel.startswith("playbooks/"):
        return "playbooks"
    if rel.startswith("help/"):
        return "help"
    return "meta"
