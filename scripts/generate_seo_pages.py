import html
import json
import pathlib
import re

ROOT = pathlib.Path(r"C:\Users\İBO\.copilot\repos\rolex-counterfeit-detector-chronospec")
BASE_URL = "https://federal216.github.io/rolex-counterfeit-detector-chronospec"
TODAY = "2026-12-02"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "-", text.lower().replace("_", "-")).strip("-")


def norm_ref(ref: str) -> str:
    s = re.sub(r"[^A-Z0-9]", "", str(ref).upper())
    if s.startswith("57111A"):
        return "57111A"
    return s


def fmt_usd(val) -> str:
    try:
        return f"${int(round(float(val))):,}"
    except Exception:
        return str(val)


def main():
    index_html = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(r"const WATCH_DB = (\{.*?\n\};)", index_html, re.S)
    assert m, "Could not locate WATCH_DB in index.html"
    wdb_models = json.loads(m.group(1)[:-1]).get("models", {})

    cat_models = json.loads((ROOT / "data" / "rolex_master_catalog.json").read_text(encoding="utf-8")).get("models", {})
    specs_models = json.loads((ROOT / "data" / "watch_specs.json").read_text(encoding="utf-8")).get("models", {})
    live_comps_raw = json.loads((ROOT / "data" / "live_market_comps.json").read_text(encoding="utf-8")).get("live_comps", {})

    # Index live_comps and watch_specs by normalized reference for clean merging
    comps_by_ref = {}
    for ck, cv in live_comps_raw.items():
        comps_by_ref[norm_ref(cv.get("reference", ck))] = cv
    specs_by_ref = {}
    for sk, sv in specs_models.items():
        specs_by_ref[norm_ref(sv.get("reference", sk))] = sv
    cat_by_ref = {}
    for rk, rv in cat_models.items():
        cat_by_ref[norm_ref(rv.get("reference", rk))] = (rk, rv)

    # Merge WATCH_DB + catalog deduplicated by reference
    merged = []
    seen_refs = set()

    for key, w in wdb_models.items():
        rnorm = norm_ref(w.get("reference", key))
        seen_refs.add(rnorm)
        cat_pair = cat_by_ref.get(rnorm, (None, {}))
        merged.append({
            "wdb_key": key,
            "slug": slugify(key),
            "data": w,
            "cat": cat_pair[1],
            "spec": specs_by_ref.get(rnorm, {}),
            "comp": comps_by_ref.get(rnorm, {}),
        })

    for key, c in cat_models.items():
        rnorm = norm_ref(c.get("reference", key))
        if rnorm in seen_refs:
            continue
        seen_refs.add(rnorm)
        merged.append({
            "wdb_key": None,
            "slug": slugify(key),
            "data": c,
            "cat": c,
            "spec": specs_by_ref.get(rnorm, {}),
            "comp": comps_by_ref.get(rnorm, {}),
        })

    watches_dir = ROOT / "watches"
    watches_dir.mkdir(parents=True, exist_ok=True)

    seen_slugs = set()
    for item in merged:
        slug = item["slug"]
        assert slug not in seen_slugs, f"Duplicate watch slug: {slug}"
        seen_slugs.add(slug)

        d = item["data"]
        cat = item["cat"]
        spec = item["spec"]
        comp = item["comp"]

        name = d.get("name", "Luxury Timepiece")
        ref = d.get("reference", "")
        family = d.get("family") or cat.get("family") or "Luxury Horology"
        era = d.get("era") or spec.get("production_years") or cat.get("era") or "Verified Reference Period"
        calibre = d.get("calibre") or spec.get("calibre") or cat.get("calibre") or "Factory Mechanical Calibre"
        case_spec = d.get("case_spec") or cat.get("case_spec") or "Factory Case & Bracelet Architecture"

        msrp = d.get("retail_msrp") or comp.get("retail_msrp") or cat.get("retail_msrp")
        fair = comp.get("current_fair_comp_avg") or d.get("fair_market_avg") or cat.get("fair_market_avg")
        mrange = comp.get("comp_range_usd") or d.get("market_range") or cat.get("market_range")

        # Merge authenticity vectors + counterfeit risk zones cleanly
        vectors = []
        for src_list in [
            d.get("authenticity_vectors", []),
            cat.get("authenticity_vectors", []),
            spec.get("counterfeit_risk_zones", []),
        ]:
            for v in src_list:
                if v and v not in vectors:
                    vectors.append(v)

        # Merge chronic faults / common issues
        faults = []
        seen_issues = set()
        for flist in [d.get("chronic_faults", []), cat.get("chronic_faults", []), spec.get("common_issues", [])]:
            for f in flist:
                issue = f.get("issue", "")
                if issue and issue.lower() not in seen_issues:
                    seen_issues.add(issue.lower())
                    faults.append(f)

        # Merge deductions
        deductions = {}
        for dmap in [spec.get("negotiation_deductions", {}), cat.get("deductions", {}), d.get("deductions", {})]:
            for dk, dv in dmap.items():
                deductions[dk] = dv

        canonical_url = f"{BASE_URL}/watches/{slug}/"
        title_text = f"{name} (Ref. {ref}) Counterfeit Tells, Chronic Faults & Market Value | ChronoSpec AI"
        fair_str = fmt_usd(fair) if fair else "Tracked"
        range_str = f"{fmt_usd(mrange[0])} – {fmt_usd(mrange[1])}" if mrange and len(mrange) == 2 else "Secondary Comps Tracked"
        msrp_str = fmt_usd(msrp) if msrp else "Discontinued / Collector"
        desc_text = (
            f"Forensic counterfeit detection & pre-purchase audit for the {name} (Ref. {ref}). "
            f"Calibre {calibre}. Secondary fair market average {fair_str} ({range_str}), "
            f"super-clone tells, mechanical faults, and dealer counter-offer deductions."
        )

        cta_href = f"../../?model={html.escape(item['wdb_key'])}#watchSelect" if item["wdb_key"] else "../../#watchSelect"

        vectors_html = "\n".join(
            f'<li class="flex items-start gap-3 bg-black/40 border border-zinc-800 rounded-xl p-3.5 text-xs text-zinc-200 leading-relaxed">'
            f'<span class="text-amber-400 font-mono font-bold shrink-0">0{i+1}</span>'
            f'<span>{html.escape(v)}</span></li>'
            for i, v in enumerate(vectors)
        ) or '<li class="text-xs text-zinc-400">Rehaut engraving alignment, laser-etched coronet, and movement balance bridge verification.</li>'

        faults_html = "\n".join(
            f'<div class="bg-[#0e131b] border border-rose-500/30 rounded-xl p-4 space-y-1.5">'
            f'<div class="flex items-center justify-between gap-2">'
            f'<span class="text-sm font-bold text-white">{html.escape(str(f.get("issue", "")))}</span>'
            f'<span class="text-xs font-mono font-bold text-rose-400">-{html.escape(fmt_usd(f.get("cost", 0)))} Est.</span>'
            f'</div>'
            f'<p class="text-xs text-zinc-300 leading-relaxed">{html.escape(str(f.get("detail", "")))}</p>'
            f'</div>'
            for f in faults
        ) or '<div class="text-xs text-zinc-400">Timegrapher amplitude check (&ge;270° full wind) and pressure gasket audit recommended.</div>'

        ded_rows = "\n".join(
            f'<div class="flex items-center justify-between border-b border-zinc-800/80 py-2.5 text-xs">'
            f'<span class="text-zinc-300 font-mono">{html.escape(dk.replace("_", " ").title())}</span>'
            f'<span class="text-amber-400 font-mono font-bold">-{html.escape(fmt_usd(dv))}</span>'
            f'</div>'
            for dk, dv in deductions.items()
        )

        comp_block = ""
        if comp:
            comp_block = f"""
    <section class="bg-[#0d121a] border border-emerald-500/30 rounded-2xl p-6 space-y-4">
      <div class="flex items-center justify-between flex-wrap gap-2">
        <h2 class="text-lg font-black text-white">Live Secondary Market Spread</h2>
        <span class="text-xs font-mono text-emerald-400">Active Listings Tracked: {html.escape(str(comp.get("active_market_listings", "—")))} &bull; Avg Clear: {html.escape(str(comp.get("avg_days_to_clear", "—")))} days</span>
      </div>
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 text-xs font-mono">
        <div class="bg-black/40 border border-zinc-800 rounded-xl p-3">
          <div class="text-zinc-400">Dealer Avg Ask</div>
          <div class="text-base font-bold text-white mt-1">{html.escape(fmt_usd(comp.get("current_dealer_avg_ask", 0)))}</div>
        </div>
        <div class="bg-black/40 border border-zinc-800 rounded-xl p-3">
          <div class="text-zinc-400">Markup Spread</div>
          <div class="text-base font-bold text-rose-400 mt-1">+{html.escape(fmt_usd(comp.get("dealer_markup_spread_usd", 0)))}</div>
        </div>
        <div class="bg-black/40 border border-zinc-800 rounded-xl p-3">
          <div class="text-zinc-400">Weekly Momentum</div>
          <div class="text-base font-bold text-sky-400 mt-1">{html.escape(str(comp.get("weekly_momentum_pct", 0)))}%</div>
        </div>
        <div class="bg-black/40 border border-zinc-800 rounded-xl p-3">
          <div class="text-zinc-400">Target Cash Offer</div>
          <div class="text-base font-bold text-emerald-400 mt-1">{html.escape(fmt_usd(comp.get("target_cash_counter_offer", 0)))}</div>
        </div>
      </div>
    </section>"""

        related = [m for m in merged if m["slug"] != slug and (m["data"].get("family") == family or m["cat"].get("family") == family)][:6]
        if len(related) < 3:
            related = [m for m in merged if m["slug"] != slug][:6]
        related_html = "\n".join(
            f'<a href="../{m["slug"]}/" class="block bg-[#0d121a] border border-zinc-800 hover:border-amber-400/60 rounded-xl p-4 transition group">'
            f'<div class="text-[11px] font-mono text-amber-400">Ref. {html.escape(str(m["data"].get("reference", "")))}</div>'
            f'<div class="text-sm font-bold text-white group-hover:text-amber-300 mt-1">{html.escape(str(m["data"].get("name", "")))}</div>'
            f'<div class="text-xs font-mono text-emerald-400 mt-1">Fair Avg: {html.escape(fmt_usd(m["data"].get("fair_market_avg", 0)))}</div>'
            f'</a>'
            for m in related
        )

        ld_json = json.dumps(
            {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "ChronoSpec AI", "item": f"{BASE_URL}/"},
                            {"@type": "ListItem", "position": 2, "name": "All Watch References", "item": f"{BASE_URL}/watches/"},
                            {"@type": "ListItem", "position": 3, "name": f"{name} ({ref})", "item": canonical_url},
                        ],
                    },
                    {
                        "@type": "Product",
                        "name": f"{name} (Ref. {ref}) Forensic Authentication Dossier",
                        "description": desc_text,
                        "sku": ref,
                        "brand": {"@type": "Brand", "name": "ChronoSpec AI"},
                        "offers": {
                            "@type": "Offer",
                            "url": f"{BASE_URL}/#watchSelect",
                            "priceCurrency": "USD",
                            "price": "89.00",
                            "availability": "https://schema.org/InStock",
                        },
                    },
                ],
            },
            ensure_ascii=False,
        )

        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title_text)}</title>
  <meta name="description" content="{html.escape(desc_text)}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{html.escape(canonical_url)}">

  <meta property="og:type" content="article">
  <meta property="og:site_name" content="ChronoSpec AI">
  <meta property="og:url" content="{html.escape(canonical_url)}">
  <meta property="og:title" content="{html.escape(title_text)}">
  <meta property="og:description" content="{html.escape(desc_text)}">
  <meta property="og:image" content="{BASE_URL}/whop_chronospec_cover.jpg">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title_text)}">
  <meta name="twitter:description" content="{html.escape(desc_text)}">

  <script type="application/ld+json">{ld_json}</script>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
  <style>body {{ background-color: #06090e; color: #f4f4f5; font-family: 'Inter', system-ui, sans-serif; }} .font-mono {{ font-family: 'JetBrains Mono', monospace; }}</style>
</head>
<body class="min-h-screen bg-[#06090e] text-zinc-100 antialiased">
  <nav class="border-b border-zinc-800/80 bg-black/75 backdrop-blur-md sticky top-0 z-40">
    <div class="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between gap-4">
      <div class="flex items-center gap-3 min-w-0">
        <a href="../../" class="font-extrabold tracking-tight text-white shrink-0">CHRONOSPEC<span class="text-amber-400">.AI</span></a>
        <span class="hidden sm:inline text-zinc-600">/</span>
        <a href="../" class="hidden sm:inline text-xs font-mono text-zinc-400 hover:text-amber-400 transition truncate">All {len(merged)} References</a>
      </div>
      <a href="{cta_href}" class="shrink-0 px-4 py-2 rounded-lg bg-gradient-to-r from-amber-500 to-yellow-400 text-black font-extrabold text-xs uppercase tracking-wider hover:brightness-110 transition">
        Audit Ref. {html.escape(ref)} &rarr;
      </a>
    </div>
  </nav>

  <main class="max-w-5xl mx-auto px-4 py-10 sm:py-14 space-y-10">
    <nav aria-label="Breadcrumb" class="text-xs font-mono text-zinc-400 flex flex-wrap items-center gap-2">
      <a href="../../" class="hover:text-amber-400">Home</a>
      <span>/</span>
      <a href="../" class="hover:text-amber-400">Watch Directory</a>
      <span>/</span>
      <span class="text-amber-400">Ref. {html.escape(ref)}</span>
    </nav>

    <header class="space-y-4">
      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-amber-500/15 border border-amber-500/40 text-amber-400 text-xs font-mono font-bold uppercase tracking-wider">
        <span>{html.escape(str(family))}</span>
        <span>&bull;</span>
        <span>Ref. {html.escape(ref)}</span>
        <span>&bull;</span>
        <span>{html.escape(str(era))}</span>
      </div>
      <h1 class="text-3xl sm:text-5xl font-black tracking-tight text-white leading-tight">
        {html.escape(name)} (Ref. {html.escape(ref)}) — Counterfeit &amp; Valuation Audit
      </h1>
      <p class="text-sm sm:text-base text-zinc-300 max-w-3xl leading-relaxed">
        Forensic super-clone detection checkpoints, Calibre tolerances, chronic mechanical failure costs, and verified secondary market comps for the <strong class="text-white">{html.escape(name)}</strong>.
      </p>
      <div class="pt-2 flex flex-wrap gap-3">
        <a href="{cta_href}" class="px-6 py-3.5 rounded-xl bg-gradient-to-r from-amber-500 to-yellow-400 text-black font-extrabold text-xs sm:text-sm uppercase tracking-wider hover:brightness-110 transition shadow-lg">
          Run Live Ref. {html.escape(ref)} Audit &rarr;
        </a>
        <a href="../" class="px-5 py-3.5 rounded-xl bg-zinc-900 border border-zinc-700 hover:border-amber-400 text-zinc-200 font-bold text-xs uppercase tracking-wider transition">
          All {len(merged)} Watch Guides
        </a>
      </div>
    </header>

    <section class="grid grid-cols-2 md:grid-cols-4 gap-4">
      <div class="bg-[#0d121a] border border-zinc-800 rounded-2xl p-4">
        <div class="text-[11px] font-mono text-zinc-400 uppercase">Fair Market Average</div>
        <div class="text-xl sm:text-2xl font-black text-emerald-400 font-mono mt-1">{html.escape(fair_str)}</div>
      </div>
      <div class="bg-[#0d121a] border border-zinc-800 rounded-2xl p-4">
        <div class="text-[11px] font-mono text-zinc-400 uppercase">Secondary Range</div>
        <div class="text-base sm:text-lg font-bold text-white font-mono mt-1">{html.escape(range_str)}</div>
      </div>
      <div class="bg-[#0d121a] border border-zinc-800 rounded-2xl p-4">
        <div class="text-[11px] font-mono text-zinc-400 uppercase">Original Retail MSRP</div>
        <div class="text-base sm:text-lg font-bold text-amber-400 font-mono mt-1">{html.escape(msrp_str)}</div>
      </div>
      <div class="bg-[#0d121a] border border-zinc-800 rounded-2xl p-4">
        <div class="text-[11px] font-mono text-zinc-400 uppercase">Movement Calibre</div>
        <div class="text-xs sm:text-sm font-bold text-sky-300 font-mono mt-1">{html.escape(str(calibre))}</div>
      </div>
    </section>

    {comp_block}

    <section class="grid grid-cols-1 lg:grid-cols-12 gap-6">
      <div class="lg:col-span-7 space-y-4">
        <h2 class="text-xl font-black text-white">Super-Clone &amp; Franken-Watch Detection Vectors</h2>
        <ul class="space-y-3">{vectors_html}</ul>
      </div>
      <div class="lg:col-span-5 bg-[#0d121a] border border-zinc-800 rounded-2xl p-6 space-y-4 h-fit">
        <h2 class="text-lg font-black text-white">Case &amp; Deduction Benchmarks</h2>
        <p class="text-xs text-zinc-400 font-mono leading-relaxed">{html.escape(str(case_spec))}</p>
        <div class="pt-2">{ded_rows}</div>
      </div>
    </section>

    <section class="space-y-4">
      <h2 class="text-xl font-black text-white">Chronic Mechanical Faults &amp; Service Reserves</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">{faults_html}</div>
    </section>

    <section class="space-y-4">
      <div class="flex items-center justify-between">
        <h2 class="text-xl font-black text-white">Related Horology Audits</h2>
        <a href="../" class="text-xs font-mono text-amber-400 hover:underline">View All {len(merged)} References &rarr;</a>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">{related_html}</div>
    </section>
  </main>

  <footer class="border-t border-zinc-800 bg-black/90 py-10 px-4 mt-12 text-xs text-zinc-500 font-mono text-center space-y-3">
    <div class="text-white font-bold">CHRONOSPEC AI &bull; INDEPENDENT HOROLOGICAL FORENSICS</div>
    <p>Not affiliated with Rolex SA, Patek Philippe SA, Audemars Piguet, or Omega SA. Algorithmic research software only.</p>
    <div class="flex flex-wrap justify-center gap-4 text-zinc-400">
      <a href="../../" class="hover:text-amber-400">Home</a>
      <a href="../" class="hover:text-amber-400">Watch Directory</a>
      <a href="../../terms.html" class="hover:text-amber-400">Terms</a>
      <a href="../../privacy.html" class="hover:text-amber-400">Privacy</a>
      <a href="../../refund.html" class="hover:text-amber-400">Refunds</a>
    </div>
  </footer>
</body>
</html>
"""
        out_dir = watches_dir / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(page_html, encoding="utf-8")

    # Hub page watches/index.html
    grouped = {}
    for item in merged:
        fam = item["data"].get("family") or item["cat"].get("family") or "Other References"
        grouped.setdefault(fam, []).append(item)

    sections_html = []
    for fam, items in grouped.items():
        cards = []
        for m in items:
            d = m["data"]
            cards.append(
                f'<a href="{m["slug"]}/" class="block bg-[#0d121a] border border-zinc-800 hover:border-amber-400/60 rounded-xl p-4 transition group">'
                f'<div class="text-[11px] font-mono text-amber-400">Ref. {html.escape(str(d.get("reference", "")))}</div>'
                f'<div class="text-sm font-bold text-white group-hover:text-amber-300 mt-1">{html.escape(str(d.get("name", "")))}</div>'
                f'<div class="mt-2 flex items-center justify-between text-[11px] font-mono text-zinc-400">'
                f'<span class="text-emerald-400 font-bold">Fair Avg: {html.escape(fmt_usd(d.get("fair_market_avg", 0)))}</span>'
                f'<span>{html.escape(str(d.get("era", "")).split("(")[0].strip())}</span>'
                f'</div></a>'
            )
        sections_html.append(
            f'<section class="space-y-4">'
            f'<h2 class="text-xl font-black text-white border-b border-zinc-800 pb-2">{html.escape(str(fam))} <span class="text-xs font-mono text-amber-400 ml-2">({len(items)} references)</span></h2>'
            f'<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3.5">{"".join(cards)}</div>'
            f'</section>'
        )

    hub_canonical = f"{BASE_URL}/watches/"
    hub_title = f"All {len(merged)} Luxury Watch Reference Guides — Counterfeit Tells & Fair Value | ChronoSpec AI"
    hub_desc = f"Static horological forensic encyclopedia covering {len(merged)} Rolex, Patek Philippe, Audemars Piguet, and Omega references with super-clone detection tells and live comps."
    hub_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(hub_title)}</title>
  <meta name="description" content="{html.escape(hub_desc)}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{html.escape(hub_canonical)}">
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
  <style>body {{ background-color: #06090e; color: #f4f4f5; font-family: 'Inter', system-ui, sans-serif; }} .font-mono {{ font-family: 'JetBrains Mono', monospace; }}</style>
</head>
<body class="min-h-screen bg-[#06090e] text-zinc-100">
  <nav class="border-b border-zinc-800/80 bg-black/75 backdrop-blur-md sticky top-0 z-40">
    <div class="max-w-6xl mx-auto px-4 h-16 flex items-center justify-between">
      <a href="../" class="font-extrabold tracking-tight text-white">CHRONOSPEC<span class="text-amber-400">.AI</span></a>
      <a href="../#watchSelect" class="px-4 py-2 rounded-lg bg-gradient-to-r from-amber-500 to-yellow-400 text-black font-extrabold text-xs uppercase tracking-wider">Open Audit Tool &rarr;</a>
    </div>
  </nav>
  <main class="max-w-6xl mx-auto px-4 py-12 space-y-10">
    <header class="space-y-3">
      <div class="inline-flex px-3 py-1 rounded-full bg-amber-500/15 border border-amber-500/40 text-amber-400 text-xs font-mono font-bold uppercase">Rolex &bull; Patek Philippe &bull; Audemars Piguet &bull; Omega</div>
      <h1 class="text-3xl sm:text-5xl font-black text-white">Luxury Watch Counterfeit &amp; Reference Forensics ({len(merged)} Models)</h1>
      <p class="text-sm sm:text-base text-zinc-300 max-w-3xl">Explore reference-by-reference super-clone tells, Calibre amplitude thresholds, secondary market averages, and dealer negotiation deductions.</p>
    </header>
    {"".join(sections_html)}
  </main>
  <footer class="border-t border-zinc-800 bg-black/90 py-10 px-4 text-center text-xs text-zinc-500 font-mono">
    CHRONOSPEC AI &bull; Independent Horological Forensics &bull; <a href="../" class="text-amber-400 hover:underline">Return to Audit Engine</a>
  </footer>
</body>
</html>
"""
    (watches_dir / "index.html").write_text(hub_html, encoding="utf-8")

    # Sitemap
    urls = [
        (f"{BASE_URL}/", TODAY, "daily", "1.0"),
        (f"{BASE_URL}/watches/", TODAY, "daily", "0.95"),
        (f"{BASE_URL}/sample_chronospec_dossier.pdf", "2026-12-01", "monthly", "0.75"),
        (f"{BASE_URL}/terms.html", "2026-12-01", "yearly", "0.4"),
        (f"{BASE_URL}/privacy.html", "2026-12-01", "yearly", "0.4"),
        (f"{BASE_URL}/refund.html", "2026-12-01", "yearly", "0.4"),
    ]
    for item in merged:
        urls.append((f"{BASE_URL}/watches/{item['slug']}/", TODAY, "weekly", "0.85"))

    xml_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod, freq, prio in urls:
        xml_lines.extend([
            "  <url>",
            f"    <loc>{html.escape(loc)}</loc>",
            f"    <lastmod>{lastmod}</lastmod>",
            f"    <changefreq>{freq}</changefreq>",
            f"    <priority>{prio}</priority>",
            "  </url>",
        ])
    xml_lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(xml_lines) + "\n", encoding="utf-8")

    print(f"Generated {len(merged)} ChronoSpec watch pages + hub index + sitemap ({len(urls)} URLs).")


if __name__ == "__main__":
    main()
