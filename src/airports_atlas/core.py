"""ARA 1866 Airports Atlas — core (standard library only)."""
KIND_KEYS = ['americas', 'europe', 'asia']
DATASET = [{'name': 'Atlanta (ATL)', 'place': 'Atlanta, United States', 'kind': 'americas', 'value': 104.7, 'aux': 2, 'year': 1925}, {'name': 'Dubai (DXB)', 'place': 'Dubai, UAE', 'kind': 'asia', 'value': 87.0, 'aux': 3, 'year': 1960}, {'name': 'Dallas/Fort Worth (DFW)', 'place': 'Texas, United States', 'kind': 'americas', 'value': 81.8, 'aux': 5, 'year': 1974}, {'name': 'London Heathrow (LHR)', 'place': 'London, United Kingdom', 'kind': 'europe', 'value': 79.2, 'aux': 4, 'year': 1946}, {'name': 'Tokyo Haneda (HND)', 'place': 'Tokyo, Japan', 'kind': 'asia', 'value': 78.7, 'aux': 3, 'year': 1931}, {'name': 'Denver (DEN)', 'place': 'Denver, United States', 'kind': 'americas', 'value': 77.8, 'aux': 1, 'year': 1995}, {'name': 'Istanbul (IST)', 'place': 'Istanbul, Türkiye', 'kind': 'europe', 'value': 76.0, 'aux': 1, 'year': 2018}, {'name': 'Los Angeles (LAX)', 'place': 'Los Angeles, United States', 'kind': 'americas', 'value': 75.1, 'aux': 9, 'year': 1930}, {'name': "Chicago O'Hare (ORD)", 'place': 'Chicago, United States', 'kind': 'americas', 'value': 73.9, 'aux': 4, 'year': 1955}, {'name': 'São Paulo Guarulhos (GRU)', 'place': 'São Paulo, Brazil', 'kind': 'americas', 'value': 41.3, 'aux': 3, 'year': 1985}]

def insight(items):
    if not items:
        return 0
    top = max(items, key=lambda i: i["value"])
    return 45 + 20 * (int(top["aux"]) - 1)

def recommended_connection(item):
    """Suggested minimum connection minutes: base + terminal changes."""
    return 45 + 20 * (int(item["aux"]) - 1)

def analyze(items, threshold=0, kind="all"):
    out = [dict(i) for i in items
           if i["value"] >= threshold and (kind in ("", "all") or i["kind"] == kind)]
    out.sort(key=lambda i: -i["value"])
    total = sum(i["value"] for i in out)
    for i in out:
        i["share_pct"] = round(100 * i["value"] / total, 2) if total else 0
        i["recommended_connection_min"] = recommended_connection(i)
    return {"agent": "ara1866", "name": 'Airports Atlas', "port": 18660, "items": out,
            "summary": {"count": len(out), "total": round(total, 2),
                         "mean": round(total / len(out), 2) if out else 0,
                         "top_name": out[0]["name"] if out else "",
                         "top_value": out[0]["value"] if out else 0,
                         "insight": insight(items),
                         "kinds": {k: sum(1 for i in out if i["kind"] == k) for k in KIND_KEYS}}}

def demo():
    return analyze(DATASET, 0, "all")

def chart_svg():
    import html as _h
    rep = demo(); items = rep["items"][:8]; mx = max(i["value"] for i in items)
    rows = ""
    for idx, i in enumerate(items):
        y = 70 + idx * 52; w = 520 * i["value"] / mx
        rows += (f'<text x="24" y="{y+18}" fill="#dbe7f5" font-size="15">{_h.escape(i["name"][:34])}</text>'
                 f'<rect x="300" y="{y}" width="{w:.1f}" height="24" rx="8" fill="#818cf8"/>'
                 f'<text x="{308+w:.1f}" y="{y+18}" fill="#c084fc" font-size="15">{i["value"]:g}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 520">'
            f'<rect width="980" height="520" rx="24" fill="#0b1220"/>'
            f'<text x="24" y="42" fill="#ffffff" font-size="24" font-weight="700">'
            f'{_h.escape(rep["name"])} — {_h.escape('Passengers (million/year)')}</text>{rows}</svg>\n')
