"""Format angka gaya Indonesia untuk seluruh lapisan presentasi."""


def fmt_int(value: float) -> str:
    return f"{value:,.0f}".replace(",", ".")


def fmt_dec(value: float, digits: int = 2) -> str:
    text = f"{value:,.{digits}f}"
    return text.replace(",", "\u00a7").replace(".", ",").replace("\u00a7", ".")


def fmt_pct(value: float, digits: int = 1) -> str:
    return f"{fmt_dec(value, digits)}%"


def fmt_signed_pct(value: float, digits: int = 1) -> str:
    sign = "+" if value > 0 else ""
    return f"{sign}{fmt_dec(value, digits)}%"


def fmt_usd(value: float) -> str:
    """Nominal penuh, misal $2.297.201."""
    sign = "-" if value < 0 else ""
    return f"{sign}${fmt_int(abs(value))}"


def fmt_usd_compact(value: float) -> str:
    """Nominal ringkas untuk catatan, misal $2,30 jt."""
    sign = "-" if value < 0 else ""
    value = abs(value)
    if value >= 1_000_000:
        return f"{sign}${fmt_dec(value / 1_000_000, 2)} jt"
    if value >= 1_000:
        return f"{sign}${fmt_dec(value / 1_000, 0)} rb"
    return f"{sign}${fmt_int(value)}"
