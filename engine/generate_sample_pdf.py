import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EDGE_BIN = os.environ.get("EDGE_BIN") or shutil.which("msedge") or shutil.which("chromium") or r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;600;700&display=swap');

@page {
  size: A4 portrait;
  margin: 0;
}

* {
  box-sizing: border-box;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}

body {
  margin: 0;
  padding: 0;
  background: #ffffff;
  color: #1e293b;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  font-size: 13.2px;
  line-height: 1.56;
}

.page {
  width: 210mm;
  height: 297mm;
  padding: 13mm 15mm 12mm 15mm;
  page-break-after: always;
  background: #ffffff;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
}

.page:last-child {
  page-break-after: auto;
}

.header {
  background: #0f172a;
  color: #ffffff;
  border-top: 3.5px solid #d4af37;
  border-radius: 9px;
  padding: 12px 16px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 13px;
}

.brand-wrap {
  display: flex;
  align-items: center;
  gap: 11px;
}

.logo-sq {
  width: 40px;
  height: 40px;
  border-radius: 8px;
  background: linear-gradient(135deg, #b45309, #eab308);
  color: #0f172a;
  font-weight: 900;
  font-size: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.brand-title {
  font-size: 15px;
  font-weight: 900;
  letter-spacing: 0.03em;
  color: #ffffff;
}

.brand-sub {
  font-family: 'JetBrains Mono', monospace;
  font-size: 8.8px;
  font-weight: 700;
  color: #fcd34d;
  margin-top: 2px;
}

.header-meta {
  text-align: right;
  font-family: 'JetBrains Mono', monospace;
  font-size: 8.6px;
  color: #cbd5e1;
  line-height: 1.45;
}

.edition-pill {
  display: inline-block;
  margin-top: 3px;
  padding: 2.5px 7px;
  border-radius: 4px;
  background: rgba(212, 175, 55, 0.16);
  border: 1px solid rgba(212, 175, 55, 0.55);
  color: #fde68a;
  font-size: 7.8px;
  font-weight: 800;
}

.body-stack {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
}

.footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 9px;
  border-top: 1px solid #cbd5e1;
  margin-top: 10px;
}

.footer-left {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 9.2px;
  font-weight: 800;
  color: #0f172a;
}

.footer-mark {
  width: 22px;
  height: 22px;
  border-radius: 5px;
  border: 1px solid #d4af37;
  background: #fffbeb;
  color: #92400e;
  font-weight: 900;
  font-size: 9px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.footer-right {
  text-align: right;
  font-family: 'JetBrains Mono', monospace;
  font-size: 7.6px;
  color: #64748b;
  line-height: 1.4;
}

h2 {
  font-size: 17.5px;
  font-weight: 900;
  color: #0f172a;
  margin: 0 0 4px 0;
  letter-spacing: -0.01em;
}

h3 {
  font-size: 13px;
  font-weight: 800;
  color: #0f172a;
  margin: 0 0 6px 0;
}

.lead {
  font-size: 11.4px;
  color: #475569;
  margin: 0;
  line-height: 1.5;
}

.sec-banner {
  background: #f8fafc;
  border-left: 4px solid #d4af37;
  border-top: 1px solid #e2e8f0;
  border-right: 1px solid #e2e8f0;
  border-bottom: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 12px 15px;
}

.hero-card {
  background: linear-gradient(135deg, #fffbeb 0%, #f8fafc 100%);
  border: 1px solid #fcd34d;
  border-radius: 10px;
  padding: 15px 17px;
}

.card {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 10px;
  padding: 14px 16px;
}

.card-white {
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 10px;
  padding: 14px 16px;
}

.card-warn {
  background: #fffbeb;
  border: 1px solid #fcd34d;
  border-radius: 10px;
  padding: 14px 16px;
}

.card-crit {
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 10px;
  padding: 14px 16px;
}

.card-ok {
  background: #ecfdf5;
  border: 1px solid #a7f3d0;
  border-radius: 10px;
  padding: 14px 16px;
}

.kpi-grid-3 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
}

.kpi-grid-4 {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
}

.two-col {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.kpi-box {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 9px;
  padding: 14px 12px;
  text-align: center;
}

.kpi-label {
  font-family: 'JetBrains Mono', monospace;
  font-size: 8.8px;
  font-weight: 700;
  color: #64748b;
  letter-spacing: 0.04em;
}

.kpi-val {
  font-family: 'JetBrains Mono', monospace;
  font-size: 21px;
  font-weight: 800;
  margin: 5px 0 3px 0;
}

.kpi-sub {
  font-size: 9.8px;
  color: #64748b;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-size: 11.2px;
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 9px;
  overflow: hidden;
}

th {
  background: #f1f5f9;
  color: #334155;
  font-family: 'JetBrains Mono', monospace;
  font-size: 8.8px;
  font-weight: 800;
  text-align: left;
  padding: 9.5px 11px;
  border-bottom: 1px solid #cbd5e1;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}

td {
  padding: 9px 11px;
  border-bottom: 1px solid #e2e8f0;
  vertical-align: top;
  color: #334155;
  line-height: 1.48;
}

tr:last-child td {
  border-bottom: none;
}

.badge {
  display: inline-block;
  padding: 2.5px 7px;
  border-radius: 4px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 8.2px;
  font-weight: 800;
  white-space: nowrap;
}

.badge-ok { background: #ecfdf5; color: #059669; border: 1px solid #a7f3d0; }
.badge-warn { background: #fffbeb; color: #b45309; border: 1px solid #fcd34d; }
.badge-crit { background: #fef2f2; color: #dc2626; border: 1px solid #fecaca; }
.badge-gold { background: #fefce8; color: #854d0e; border: 1px solid #fde047; }

.mono { font-family: 'JetBrains Mono', monospace; }
.neg { color: #dc2626; font-weight: 800; font-family: 'JetBrains Mono', monospace; white-space: nowrap; }
.pos { color: #059669; font-weight: 800; font-family: 'JetBrains Mono', monospace; white-space: nowrap; }

.list-tight {
  margin: 5px 0 0 0;
  padding-left: 16px;
  font-size: 11px;
  line-height: 1.58;
  color: #334155;
}

.list-tight li {
  margin-bottom: 5.5px;
}

.step-row {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 10px;
  padding: 9px 12px;
  background: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 7px;
  font-size: 10.8px;
}

.seal-circle {
  width: 102px;
  height: 102px;
  border-radius: 50%;
  border: 2.5px solid #d4af37;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #fffbeb;
  flex-shrink: 0;
}

.seal-inner {
  width: 88px;
  height: 88px;
  border-radius: 50%;
  border: 1px solid #b45309;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  font-family: 'JetBrains Mono', monospace;
  padding: 5px;
}

.memo-box {
  background: #0f172a;
  color: #e2e8f0;
  border-radius: 10px;
  padding: 16px 18px;
  font-family: 'JetBrains Mono', monospace;
  font-size: 10.2px;
  line-height: 1.62;
}

.bar-track {
  width: 100%;
  height: 7px;
  background: #e2e8f0;
  border-radius: 4px;
  overflow: hidden;
  margin-top: 4px;
}

.bar-fill {
  height: 100%;
  border-radius: 4px;
}
"""


def header(section):
    return f"""
    <div class="header">
      <div class="brand-wrap">
        <div class="logo-sq">CS</div>
        <div>
          <div class="brand-title">CHRONOSPEC AI &bull; HOROLOGICAL FORENSIC DOSSIER</div>
          <div class="brand-sub">{section}</div>
        </div>
      </div>
      <div class="header-meta">
        <div>REF: ROLEX DAYTONA 116500LN / CALIBRE 4130</div>
        <div>AUDIT ID: #CHR-2026-SAMPLE-VIP</div>
        <div class="edition-pill">ILLUSTRATIVE SPECIMEN &bull; 10-PAGE EDITION</div>
      </div>
    </div>
    """


def footer(page_num, total=10):
    return f"""
    <div class="footer">
      <div class="footer-left">
        <div class="footer-mark">CS</div>
        <span>CHRONOSPEC AI &bull; AUTONOMOUS HOROLOGY INTELLIGENCE ENGINE</span>
      </div>
      <div class="footer-right">
        <div>INDEPENDENT AI HOROLOGICAL RESEARCH &bull; NOT AFFILIATED WITH ROLEX SA &bull; VERIFY IN PERSON</div>
        <div>SPECIMEN REFERENCE DOSSIER &bull; PAGE {page_num} OF {total}</div>
      </div>
    </div>
    """


def build_html():
    pages = []

    # PAGE 1
    pages.append(f"""
    <div class="page">
      {header("SECTION 1 &bull; EXECUTIVE APPRAISAL &amp; VALUATION CERTIFICATE")}
      <div class="body-stack">
        <div class="hero-card">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
            <span class="badge badge-gold">GENEVA CHRONOGRAPH PLATFORM</span>
            <span class="mono" style="font-size:8.4px; font-weight:800; color:#92400e;">BUYER NEGOTIATION LEVERAGE: 78 / 100</span>
          </div>
          <h2>Rolex Cosmograph Daytona Ceramic (Ref. 116500LN &bull; Black/White Panda)</h2>
          <p style="margin:0; font-size:10.3px; color:#334155;">
            <strong>Calibre:</strong> In-House Manufacture Calibre 4130 Column-Wheel Vertical Clutch &bull; <strong>Case:</strong> 40mm Oystersteel 904L &bull; Cerachrom Bezel &bull; <strong>Period:</strong> 2016&ndash;2023 Production<br>
            <span style="color:#64748b; font-size:9px;">Illustrative Pre-Purchase Specimen Benchmark showing exact deduction mechanics and authentication workflow.</span>
          </p>
        </div>

        <div class="kpi-grid-3">
          <div class="kpi-box"><div class="kpi-label">SELLER ASKING PRICE</div><div class="kpi-val" style="color:#0f172a;">$33,500</div><div class="kpi-sub">Retail Dealer Chrono24 Ask</div></div>
          <div class="kpi-box"><div class="kpi-label">SECONDARY COMP MEAN</div><div class="kpi-val" style="color:#059669;">$29,800</div><div class="kpi-sub">Cleared Escrow Benchmark</div></div>
          <div class="kpi-box"><div class="kpi-label">TARGET WIRE BID</div><div class="kpi-val" style="color:#b45309;">$26,100</div><div class="kpi-sub">Risk-Adjusted Offer Target</div></div>
        </div>

        <div class="card-white">
          <h3>Mandatory Deductions Applied to Asking Price (Total: -$7,400)</h3>
          <table>
            <colgroup><col style="width:31%;"><col style="width:54%;"><col style="width:15%;"></colgroup>
            <thead><tr><th>Specimen Risk / Flaw Factor</th><th>Collector Market Liquidity Rationale</th><th style="text-align:right;">Deduction</th></tr></thead>
            <tbody>
              <tr><td><strong>Missing Guarantee Card &amp; NFC Papers</strong></td><td>Watches lacking original warranty paperwork trigger severe collector distrust &amp; liquidity haircut.</td><td class="neg" style="text-align:right;">-$3,500</td></tr>
              <tr><td><strong>Over-Polished Lugs &amp; Soft Chamfers</strong></td><td>Rotary wheel buffing rounded crisp factory lug bevels and mismatched brushed lug grain.</td><td class="neg" style="text-align:right;">-$1,900</td></tr>
              <tr><td><strong>Overdue Calibre 4130 Service (&gt;6 Yrs)</strong></td><td>Low amplitude (&lt;240&deg;) indicates synthetic oil thickening on chronograph coupling clutch.</td><td class="neg" style="text-align:right;">-$1,200</td></tr>
              <tr><td><strong>Two Missing Full Steel Bracelet Links</strong></td><td>Replacement Oyster 904L Easylink links retail ~$400 each through Authorized Dealers.</td><td class="neg" style="text-align:right;">-$800</td></tr>
            </tbody>
          </table>
          <div style="margin-top:8px; padding:7px 10px; background:#f1f5f9; border-radius:6px; font-family:'JetBrains Mono', monospace; font-size:8.6px; font-weight:700; color:#0f172a;">
            EXACT RECONCILIATION: $33,500 (ASKING) - $7,400 (DEDUCTIONS) = $26,100 (FIRM WIRE TARGET &bull; -$3,700 BELOW NAKED COMP MEAN)
          </div>
        </div>

        <div class="card" style="padding:10px 14px;">
          <h3>ChronoSpec 10-Section Forensic Architecture Overview</h3>
          <div class="two-col" style="font-size:9.6px; color:#334155;">
            <div><strong>&bull; Sec 1&ndash;2:</strong> Valuation Audit &amp; Dial / Coronet Micro-Loupe Tests<br><strong>&bull; Sec 3&ndash;4:</strong> Case Chamfers, Timegrapher &amp; Calibre Maintenance</div>
            <div><strong>&bull; Sec 5&ndash;7:</strong> Dealer Script, Cerachrom Bezel &amp; Rehaut/Clasp Checks<br><strong>&bull; Sec 8&ndash;10:</strong> NFC Warranty, Stolen Registries &amp; 10-Point Escrow Gate</div>
          </div>
        </div>

        <div style="display:flex; gap:12px; align-items:center;">
          <div class="card" style="flex:1; font-size:8.8px; color:#475569; margin:0;">
            <strong style="color:#92400e;">LEGAL COMPLIANCE &amp; INDEPENDENT SOFTWARE ADVISORY NOTICE:</strong><br>
            1. Synthesized from public secondary watch auction records, collector reference archives, and horological inspection methodologies.<br>
            2. ChronoSpec AI is an independent software research product not affiliated with Rolex SA, Patek Philippe, or Audemars Piguet. Physical inspection by a qualified watchmaker with caseback removal is always recommended before wiring funds.
          </div>
          <div class="seal-circle">
            <div class="seal-inner">
              <div style="font-size:6.8px; font-weight:800; color:#92400e;">SWISS HOROLOGY</div>
              <div style="font-size:8.2px; font-weight:900; color:#0f172a; margin:3px 0;">FORENSIC</div>
              <div style="font-size:6.8px; font-weight:800; color:#059669;">AUDIT 2026</div>
            </div>
          </div>
        </div>
      </div>
      {footer(1)}
    </div>
    """)

    # PAGE 2
    pages.append(f"""
    <div class="page">
      {header("SECTION 2 &bull; MACRO DIAL, HANDS &amp; SUPERCLONE TELLS")}
      <div class="body-stack">
        <div class="sec-banner">
          <h2>Dial Pad-Printing, Hands Pinion &amp; Replica Detection Checklist</h2>
          <p class="lead">Inspect these micro-features under 10x&ndash;20x magnification to separate factory Geneva tooling from high-grade Clean/VSF clones:</p>
        </div>

        <table>
          <colgroup><col style="width:24%;"><col style="width:39%;"><col style="width:37%;"></colgroup>
          <thead><tr><th>Authentication Vector</th><th>Genuine Rolex Factory Standard</th><th>Known Superclone / Replica Tell</th></tr></thead>
          <tbody>
            <tr><td><strong>6 o'clock Laser Coronet</strong></td><td>Ultra-faint etched crown in sapphire crystal; 7 tiny dots form oval ring; invisible without angled light.</td><td>Over-etched hazy gray engraving visible straight-on from arm's length with blurry pixel dots.</td></tr>
            <tr><td><strong>Hands Cap &amp; Sub-Dial</strong></td><td>White gold hands stamped clean with domed mirror center pinion; recessed concentric guilloch&eacute; sub-rings.</td><td>Flat punched hand edges, recessed cratered pinion shaft, milky/grainy printed sub-dial fonts.</td></tr>
            <tr><td><strong>Dial Serif Typography</strong></td><td>Sharp razor-clean pad-printed "COSMOGRAPH" &amp; subtle red "DAYTONA" curve tracing sub-register.</td><td>Uneven ink bleeding under 10x loupe or crooked floating spacing on "SUPERLATIVE" lines.</td></tr>
            <tr><td><strong>Chromalight Lume Glow</strong></td><td>Smooth frosty white plot fill cleanly seated inside white gold indices; vivid cyan-blue night emission.</td><td>Yellowish matte tint or slightly sunken lume fill inside sub-par rhodium-plated frames.</td></tr>
            <tr><td><strong>Crown Tube &amp; Pushers</strong></td><td>Triplock 3-dot crown screws down flush with silky gasket compression; crisp mechanical chrono click.</td><td>Gritty stem threads, crooked crown alignment, or spongy pushers on fake 7750 clones.</td></tr>
          </tbody>
        </table>

        <div class="two-col">
          <div class="card">
            <h3>Historical Production Serial Prefix Registry</h3>
            <table style="font-size:9.3px;">
              <thead><tr><th>Serial Prefix</th><th>Production Era</th><th>Engraving Zone</th></tr></thead>
              <tbody>
                <tr><td class="mono"><strong>Random (8-Char)</strong></td><td>Late 2010 &ndash; Present</td><td>6 o'clock Rehaut Ring</td></tr>
                <tr><td class="mono">G / V / M</td><td>2007 &ndash; 2010</td><td>Transition Rehaut &amp; Lugs</td></tr>
                <tr><td class="mono">Z / D / F</td><td>2003 &ndash; 2007</td><td>Lug Engravings / Papers</td></tr>
                <tr><td class="mono">Y / K / P</td><td>2000 &ndash; 2003</td><td>Stamped Hole Case Lugs</td></tr>
              </tbody>
            </table>
          </div>
          <div class="card-white">
            <h3>Warranty Card Dealer Origin (Client Codes)</h3>
            <table style="font-size:9.3px;">
              <thead><tr><th>Code</th><th>Jurisdiction</th><th>Authorized Benchmark</th></tr></thead>
              <tbody>
                <tr><td class="mono"><strong>LC 010</strong></td><td>Switzerland</td><td>Bucherer / Les Ambassadeurs</td></tr>
                <tr><td class="mono"><strong>LC 100</strong></td><td>Germany</td><td>Wempe / R&uuml;schenbeck</td></tr>
                <tr><td class="mono"><strong>LC 160</strong></td><td>United Kingdom</td><td>Watches of Switzerland</td></tr>
                <tr><td class="mono"><strong>LC 170 / 888</strong></td><td>Italy / Hong Kong</td><td>Pisa Orologeria / Oriental</td></tr>
              </tbody>
            </table>
          </div>
        </div>

        <div class="card-crit">
          <h3 style="color:#dc2626;">Known Replica Clasp Code Blacklist (Mandatory Reject)</h3>
          <p style="margin:0; font-size:10px;">Immediately walk away if the inner folding Oysterlock clasp blade bears known counterfeit factory codes: <span class="mono"><strong>7CD / 1NQ / 6R9 / 7X2</strong></span> (Clean Factory batches) or <span class="mono"><strong>7GJ / 3P3 / K9U / ST9</strong></span> without matching AD provenance.</p>
        </div>
      </div>
      {footer(2)}
    </div>
    """)

    # PAGE 3
    pages.append(f"""
    <div class="page">
      {header("SECTION 3 &bull; CASE GEOMETRY, OVER-POLISHING &amp; TIMEGRAPHER")}
      <div class="body-stack">
        <div class="sec-banner">
          <h2>Lug Horn Geometry Preservation &amp; Acoustic Escapement Specs</h2>
          <p class="lead">Amateur rotary polishing permanently erases 15% to 25% of collector equity. Pair physical chamfer geometry with Witschi bench timing checks:</p>
        </div>

        <div class="two-col">
          <div class="card">
            <h3>5-Point Case &amp; Bracelet Wear Audit</h3>
            <ul class="list-tight">
              <li><strong>45&deg; Lug Chamfers &amp; Transitions:</strong> Must transition cleanly between vertical satin lugs and high-mirror side flanks with zero canoe rounding.</li>
              <li><strong>End-Link (SEL) Step Recess:</strong> Genuine 904L end-links recess ~0.25mm cleanly below lug tops rather than protruding or rattling.</li>
              <li><strong>Crown Guard Symmetry:</strong> Compare upper vs lower shoulder bevel thickness around Triplock crown using calipers.</li>
              <li><strong>Laser-Weld Repair Tells:</strong> Look under oblique light for tiny porosity pinholes on lug corners filled to mask deep dings.</li>
              <li><strong>Oyster Bracelet Stretch Test:</strong> Hold horizontally; droop exceeding 15&deg; indicates pin wear (-$1,100 refurbishment).</li>
            </ul>
          </div>
          <div class="card-white">
            <h3>Calibre 4130 Vertical Clutch Diagnostics</h3>
            <div style="display:flex; flex-direction:column; gap:7px;">
              <div class="step-row"><span><strong>Sweep Second Hand Start:</strong> Must engage smoothly on pusher press without micro-stutter or jump.</span><span class="badge badge-ok">VERTICAL CLUTCH</span></div>
              <div class="step-row"><span><strong>Zero-Reset Chrono Return:</strong> Sub-dial hands must snap instantly to exact 12:00:00 dead-center axis.</span><span class="badge badge-ok">ZERO SNAP</span></div>
              <div class="step-row"><span><strong>Blue Parachrom Breguet:</strong> Verify proprietary anti-magnetic hairspring coil on caseback inspection.</span><span class="badge badge-ok">GENUINE 4130</span></div>
              <div class="step-row"><span><strong>Kif Shock Jewel Retaining:</strong> Genuine Geneva bridge engraving + free-sprung Microstella timing screws.</span><span class="badge badge-crit">NO REGULATOR ARM</span></div>
            </div>
          </div>
        </div>

        <div class="kpi-grid-4">
          <div class="kpi-box"><div class="kpi-label">OSCILLATION FREQ</div><div class="kpi-val" style="font-size:16px; color:#0f172a;">28,800 vph</div><div class="kpi-sub">4 Hz / 8 Beats/Sec</div></div>
          <div class="kpi-box"><div class="kpi-label">LIFT ANGLE PRESET</div><div class="kpi-val" style="font-size:16px; color:#b45309;">52&deg;&ndash;54&deg;</div><div class="kpi-sub">Cal. 4130 Spec (52&deg;)</div></div>
          <div class="kpi-box"><div class="kpi-label">MAX BEAT ERROR</div><div class="kpi-val" style="font-size:16px; color:#059669;">&le; 0.3 ms</div><div class="kpi-sub">Impulse Pin Centering</div></div>
          <div class="kpi-box"><div class="kpi-label">DAILY RATE WINDOW</div><div class="kpi-val" style="font-size:16px; color:#059669;">-2 / +2 s/d</div><div class="kpi-sub">Superlative Standard</div></div>
        </div>

        <table>
          <thead><tr><th>Timegrapher Position (Full Wind)</th><th>Healthy Amplitude Spec</th><th>Acceptable Rate Drift</th><th>Specimen Bench Warning Trigger</th></tr></thead>
          <tbody>
            <tr><td>Dial Up (DU) / Dial Down (DD)</td><td class="pos">275&deg; &ndash; 305&deg;</td><td class="mono">-2 to +2 sec/day</td><td>Drop &lt;240&deg; indicates dry chronograph barrel/escapement lube.</td></tr>
            <tr><td>Crown Down (6U) / Crown Up</td><td class="pos">250&deg; &ndash; 280&deg;</td><td class="mono">-3 to +3 sec/day</td><td>Positional delta &gt;6s points to balance staff jewel dryness.</td></tr>
            <tr><td>Chronograph Engaged (DU)</td><td class="pos">260&deg; &ndash; 290&deg;</td><td class="mono">Delta &lt;15&deg;</td><td>Sharp amplitude crash when chrono engages flags clutch drag.</td></tr>
          </tbody>
        </table>
      </div>
      {footer(3)}
    </div>
    """)

    # PAGE 4
    pages.append(f"""
    <div class="page">
      {header("SECTION 4 &bull; MOVEMENT VULNERABILITIES &amp; 5-YEAR MAINTENANCE")}
      <div class="body-stack">
        <div class="sec-banner">
          <h2>Chronic Calibre Risks &amp; 5-Year Service Cost Architecture</h2>
          <p class="lead">Evaluate movement service liabilities before finalizing purchase price. Mechanical chronograph parts and authorized factory overhauls carry heavy fixed tariffs:</p>
        </div>

        <div class="two-col">
          <div class="card-warn">
            <h3 style="color:#b45309;">1. Vertical Clutch &amp; Chrono Coupling Overhaul</h3>
            <p style="margin:0; font-size:10px;">Watches left running with chronograph constantly engaged beyond 6&ndash;7 years develop lubrication thickening along the friction clutch plate, dragging dial-up amplitude down by 35&deg;. Authorized RSC chronograph overhaul baseline: <strong>$1,200&ndash;$1,450</strong>.</p>
          </div>
          <div class="card">
            <h3>2. Crown Tube Stripping &amp; Gasket Hardening</h3>
            <p style="margin:0; font-size:10px;">Twin-screw chronograph pushers and Triplock crown tubes contain Viton/NBR O-rings that compress over 5 years. Compromised 100m pressure seals risk moisture ingress inside silvered dials ($380&ndash;$550 crown/tube swap).</p>
          </div>
        </div>

        <table>
          <colgroup><col style="width:16%;"><col style="width:66%;"><col style="width:18%;"></colgroup>
          <thead><tr><th>Milestone</th><th>Preventative Diagnostic &amp; Servicing Scope</th><th style="text-align:right;">Specialist Est.</th></tr></thead>
          <tbody>
            <tr><td><strong>Year 1</strong></td><td>Wet/Dry Vacuum Pressure Test (100m), Triplock gasket silicon conditioning &amp; bracelet screw torque check.</td><td class="mono" style="text-align:right;">$120</td></tr>
            <tr><td><strong>Year 2</strong></td><td>Demagnetization sweep, Witschi 5-position acoustic rate timing &amp; Easylink clasp spring tension inspection.</td><td class="mono" style="text-align:right;">$160</td></tr>
            <tr><td><strong>Year 3</strong></td><td>Ultrasonic bracelet/clasp bath, ceramic insert tension inspection &amp; pusher seal re-lubrication.</td><td class="mono" style="text-align:right;">$220</td></tr>
            <tr><td><strong>Year 4</strong></td><td>Mainspring barrel torque reserve curve verification (72-hour reserve decay check) &amp; rotor axle play test.</td><td class="mono" style="text-align:right;">$320</td></tr>
            <tr><td><strong>Year 5</strong></td><td>Complete Calibre 4130 RSC/Independent teardown, ultrasonic bath, jewel oil renewal &amp; crystal gasket set.</td><td class="mono" style="text-align:right;">$1,250</td></tr>
          </tbody>
        </table>

        <div class="card-white">
          <h3>Ownership Cost Allocation vs Authorized Service Centers</h3>
          <div class="two-col" style="gap:12px; font-size:9.8px;">
            <div>
              <div style="display:flex; justify-content:space-between;"><span><strong>5-Yr Independent Specialist TCO</strong></span><span class="pos">$2,070 Total</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:62%; background:#059669;"></div></div>
            </div>
            <div>
              <div style="display:flex; justify-content:space-between;"><span><strong>Authorized RSC Full Retail Policy</strong></span><span class="neg">$3,350+ Total</span></div>
              <div class="bar-track"><div class="bar-fill" style="width:94%; background:#dc2626;"></div></div>
            </div>
          </div>
        </div>

        <div class="card-ok">
          <h3 style="color:#059669;">Do-Not-Polish Instruction When Servicing Vintage / Collectible Steel</h3>
          <p style="margin:0; font-size:10px;">Whenever submitting a clean unpolished timepiece for mechanical servicing, print <strong>&ldquo;MOVEMENT &amp; SEALS ONLY &mdash; DO NOT POLISH CASE OR BEZEL&rdquo;</strong> directly onto the watchmaker intake ticket to preserve razor lug geometry.</p>
        </div>
      </div>
      {footer(4)}
    </div>
    """)

    # PAGE 5
    pages.append(f"""
    <div class="page">
      {header("SECTION 5 &bull; DEALER COUNTER-OFFER SCRIPT &amp; ESCROW TRANSFER PROTOCOL")}
      <div class="body-stack">
        <div class="sec-banner">
          <h2>Verbatim Counter-Offer Script &amp; Remote Wire Transfer Protections</h2>
          <p class="lead">Present unemotional collector comp proof rather than emotional haggling. Never release direct bank wires to unbonded private accounts:</p>
        </div>

        <div class="memo-box">
          <div style="color:#fcd34d; font-weight:800; border-bottom:1px solid #334155; padding-bottom:7px; margin-bottom:9px;">
            VERBATIM COLLECTOR NEGOTIATION SCRIPT (EMAIL / WHATSAPP / CHRONO24 CHAT)<br>
            TARGET SPECIMEN: Rolex Daytona 116500LN &bull; Dealer Ask: $33,500 &bull; Firm Bid: $26,100
          </div>
          &ldquo;Thank you for sending the high-resolution macro images on your Daytona 116500LN. After cross-referencing cleared Chrono24 and collector escrow transactions alongside specific condition factors on this piece &mdash; notably the absence of the original guarantee card (-$3,500 naked set haircut), softened lug chamfers from prior polishing (-$1,900), overdue 4130 service (-$1,200), and two missing Oyster links (-$800) &mdash; my firm out-the-door target is <strong>$26,100 USD</strong>.<br><br>
          I have funds ready to lock immediately via Escrow.com / Chrono24 Trusted Checkout subject to a 30-second live video showing caseback movement verification or local watchmaker inspection within 72 hours of delivery. Let me know if your desk can approve $26,100 today.&rdquo;
        </div>

        <div class="two-col">
          <div class="card">
            <h3>5 Non-Negotiable Pre-Wire Safety Gates</h3>
            <ul class="list-tight">
              <li><strong>1. Escrow Protection Mandate:</strong> Use Chrono24 Trusted Checkout, Escrow.com, or established brick-and-mortar escrow. Never wire directly to unknown personal Venmo/bank accounts.</li>
              <li><strong>2. Live Random Timestamp Video:</strong> Ask seller to film setting the watch to a specific requested time (e.g., <em>&ldquo;10:18 with chrono stopped at 24s&rdquo;</em>) beside a handwritten date note.</li>
              <li><strong>3. Rehaut-to-Invoice Serial Lock:</strong> Require full 8-character rehaut serial printed on the corporate sales invoice &amp; wire agreement.</li>
            </ul>
          </div>
          <div class="card-white">
            <h3>Insured Logistics &amp; Unboxing Chain</h3>
            <ul class="list-tight">
              <li><strong>4. Armored / Declared Courier:</strong> Mandate Ferrari Logistics, Malca-Amit, Brink&rsquo;s, or ParcelPro declared insured FedEx Priority Overnight Hold-At-Location pickup.</li>
              <li><strong>5. Uncut 4K Unboxing Recording:</strong> Film sealed box labels, tamper tape, inner watch pillow, rehaut serial, and chronograph sweep in one continuous take before opening links.</li>
              <li><strong>6. Dealer Wire Hold Clause:</strong> Hold final escrow release until local watchmaker completes 72-hour caseback &amp; water test.</li>
            </ul>
          </div>
        </div>

        <div class="card-warn">
          <h3 style="color:#b45309;">Concession Pivot: Converting No-Paper Pieces Into Service Value</h3>
          <p style="margin:0; font-size:10px;">If a dealer holds firm around $27,500&ndash;$28,000 due to wholesale basis, counter by requiring a documented recent movement overhaul receipt + 2 extra 904L OEM links included ($2,000 retail value) to bridge the valuation gap cleanly.</p>
        </div>

        <div class="kpi-grid-3">
          <div class="kpi-box" style="padding:10px;"><div class="kpi-label">OPENING ESCROW BID</div><div class="kpi-val" style="font-size:16px; color:#b45309;">$26,100</div><div class="kpi-sub">Naked Set + Service Credit</div></div>
          <div class="kpi-box" style="padding:10px;"><div class="kpi-label">DEALER SERVICE PIVOT</div><div class="kpi-val" style="font-size:16px; color:#0284c7;">+$2,000</div><div class="kpi-sub">Overhaul + 2 Links Included</div></div>
          <div class="kpi-box" style="padding:10px;"><div class="kpi-label">INSPECTION ESCROW HOLD</div><div class="kpi-val" style="font-size:16px; color:#059669;">72 Hours</div><div class="kpi-sub">Watchmaker Caseback Check</div></div>
        </div>
      </div>
      {footer(5)}
    </div>
    """)

    # PAGE 6
    pages.append(f"""
    <div class="page">
      {header("SECTION 6 &bull; CERACHROM BEZEL FORENSICS &amp; PLATINUM PVD AUDIT")}
      <div class="body-stack">
        <div class="sec-banner">
          <h2>Sintered Zirconia Ceramic Bezel &amp; Tachymeter Scale Forensics</h2>
          <p class="lead">Ceramic bezels are among the easiest telltale elements separating genuine Geneva PVD sputtering from aftermarket painted resin or budget inserts:</p>
        </div>

        <table>
          <colgroup><col style="width:24%;"><col style="width:38%;"><col style="width:38%;"></colgroup>
          <thead><tr><th>Bezel Audit Vector</th><th>Authentic Factory Spec</th><th>Counterfeit / Aftermarket Defect Signature</th></tr></thead>
          <tbody>
            <tr><td><strong>Material Density</strong></td><td>Sintered Zirconium Dioxide (ZrO2), 1,500 Vickers scratch resistance; crisp satin luster.</td><td>Cheap porcelain or glossy black painted glass inserts that look overly mirror-wet under halogen light.</td></tr>
            <tr><td><strong>Platinum PVD Deposit</strong></td><td>Molded tachometer numerals coated inside a 90&deg; stepped trench via PVD Platinum sputter.</td><td>Silver paint brushed on top; gray dull flat finish that darkens, oxidizes, or rubs out with solvent.</td></tr>
            <tr><td><strong>Engraved Triangle &amp; "UNITS"</strong></td><td>Exact geometric font kerning: crisp apex dots alongside "UNITS PER HOUR" and "400" spacing.</td><td>Numerals positioned slightly too close to outer steel rim or noticeably thick flat-bottomed grooves.</td></tr>
            <tr><td><strong>Rim Stress Micro-Chips</strong></td><td>Precision bevel edge at 12 and 6 o'clock seated flush inside retaining steel bezel ring.</td><td>Micro-fractures around outer ceramic perimeter caused by careless aftermarket bezel popping.</td></tr>
            <tr><td><strong>Bezel Compression Gap</strong></td><td>Zero rotational wobble (fixed on Daytona); razor-even hair-width seat above crystal gasket.</td><td>Visible adhesive ooze or uneven 0.2mm gap between bezel ring and crystal skirt.</td></tr>
          </tbody>
        </table>

        <div class="two-col">
          <div class="card">
            <h3>Submariner / GMT Dive Scale Checks</h3>
            <ul class="list-tight">
              <li><strong>12 o'clock Luminous Pearl Pip:</strong> Genuine sapphire-capped pearl matches hour-marker lume tint cleanly and sits recessed in a tiny platinum ring.</li>
              <li><strong>120-Click Detent Tension:</strong> Unidirectional spring detent must click crisply with zero backlash wobble when pressed back gently.</li>
              <li><strong>Replacement Risk:</strong> Cracked genuine Cerachrom Daytona bezel inserts carry an out-of-pocket <strong>$1,850&ndash;$2,400</strong> replacement liability.</li>
            </ul>
          </div>
          <div class="card-white">
            <h3>10x UV &amp; Oblique Reflection Tests</h3>
            <div style="display:flex; flex-direction:column; gap:7px;">
              <div class="step-row"><span><strong>1. Warm White Gold Sheen:</strong> Genuine Pt950 numerals glow warm champagne-silver under LED angle.</span><span class="badge badge-ok">PASS SPEC</span></div>
              <div class="step-row"><span><strong>2. Step Wall Crispness:</strong> Trench walls drop sharply at 90&deg; rather than sloping gently.</span><span class="badge badge-ok">PASS SPEC</span></div>
              <div class="step-row"><span><strong>3. Gasket Seal Margin:</strong> Sapphire crystal sits proud ~0.8mm evenly above bezel plane.</span><span class="badge badge-ok">PASS SPEC</span></div>
            </div>
          </div>
        </div>

        <div class="card-ok">
          <h3 style="color:#059669;">Ceramic Inspection Verdict Rule</h3>
          <p style="margin:0; font-size:10px;">Always demand two angled 45-degree macro photographs of the tachometer "100 / 240 / 400" numerals and bezel rim edge under bright overhead light before confirming escrow lock.</p>
        </div>
      </div>
      {footer(6)}
    </div>
    """)

    # PAGE 7
    pages.append(f"""
    <div class="page">
      {header("SECTION 7 &bull; LASER REHAUT, SOLID END-LINKS &amp; CLASP FORENSICS")}
      <div class="body-stack">
        <div class="sec-banner">
          <h2>Rehaut Engraving Alignment &amp; Oysterlock Clasp Fitment Tolerances</h2>
          <p class="lead">Laser-etched rehaut typography and solid end-link tolerances verify case authenticity and detect swapped Franken-watch parts:</p>
        </div>

        <table>
          <colgroup><col style="width:24%;"><col style="width:38%;"><col style="width:38%;"></colgroup>
          <thead><tr><th>Alignment Checkpoint</th><th>Geneva Manufacturing Standard</th><th>Mismatch / Red Flag Indicator</th></tr></thead>
          <tbody>
            <tr><td><strong>12 o'clock Rehaut Coronet</strong></td><td>Micro-engraved crown centers cleanly above 12 o'clock minute track index (&le;0.1mm).</td><td>Off-center skewed dial foot or crooked aftermarket dial print shifted past index center.</td></tr>
            <tr><td><strong>Letter 'X' Rule (1&ndash;5h)</strong></td><td>Right side of flange: letter <span class="mono"><strong>X</strong></span> in "ROLEX" aligns squarely over 1, 2, 3, 4, and 5 o'clock ticks.</td><td>Continuous drifty spacing where characters straddle minute indices evenly inconsistently.</td></tr>
            <tr><td><strong>Letter 'R' Rule (7&ndash;11h)</strong></td><td>Left side of flange: letter <span class="mono"><strong>R</strong></span> in "ROLEX" aligns directly above 7, 8, 9, 10, and 11 ticks.</td><td>Blurry thick CNC cutter groove or missing metallic sheen inside engraved rehaut font.</td></tr>
            <tr><td><strong>Solid End-Link Fit</strong></td><td>Tapered end-link flush seat &le;0.05mm lug tolerance with clean 0.25mm recess shelf.</td><td>Visible daylight gap between lug shoulders and SEL or flush mismatched lug step.</td></tr>
            <tr><td><strong>Screw Pin Threading</strong></td><td>Smooth slotted 904L screws seated with purple Loctite 222 torque; clean screwdriver slot.</td><td>Chewed burr slots (-$350 link set) or cheap non-OEM spring bars wobbling inside clasp.</td></tr>
          </tbody>
        </table>

        <div class="two-col">
          <div class="card">
            <h3>Franken-Watch Bracelet Swap Detection</h3>
            <ul class="list-tight">
              <li><strong>Reference Stamping Match:</strong> Verify end-link backside model stamping matches 116500LN / 78590 Oyster architecture rather than older 78490 hollow/solid hybrids.</li>
              <li><strong>Clasp Sandblasted Shield:</strong> Modern post-2016 models display polished high-mirror inner clasp blades with laser-crisp coronet crest (replacing matte bead-blast Era).</li>
              <li><strong>Easylink 5mm Pivot Action:</strong> Flip extension must snap cleanly into closed recess with balanced spring resistance.</li>
            </ul>
          </div>
          <div class="card-white">
            <h3>Complete Full-Link Count Audit Matrix</h3>
            <table style="font-size:9.3px;">
              <thead><tr><th>Model Reference</th><th>Full Factory Link Spec</th><th>Deduction / Short Link</th></tr></thead>
              <tbody>
                <tr><td>Daytona 116500LN</td><td class="mono">13 Links (incl. Easylink)</td><td class="neg">-$400 / link missing</td></tr>
                <tr><td>Submariner 126610LN</td><td class="mono">12.5 Links (Glidelock)</td><td class="neg">-$350 / link missing</td></tr>
                <tr><td>GMT-Master II 126710</td><td class="mono">18 Jubilee / 12 Oyster</td><td class="neg">-$380 / link missing</td></tr>
                <tr><td>Day-Date 40 Gold</td><td class="mono">24 President Ceramic</td><td class="neg">-$850 / 18k link missing</td></tr>
              </tbody>
            </table>
          </div>
        </div>

        <div class="card-ok">
          <h3 style="color:#059669;">6 o'clock Serial Number &amp; End-Link Cross-Check Rule</h3>
          <p style="margin:0; font-size:10px;">For pre-purchase verification, ask the dealer to shine a direct macro flashlight into the 6 o'clock flange and read back the full 8-digit serial aloud on video to confirm exact invoice alignment before shipping.</p>
        </div>
      </div>
      {footer(7)}
    </div>
    """)

    # PAGE 8
    pages.append(f"""
    <div class="page">
      {header("SECTION 8 &bull; NFC SMART WARRANTY CARD &amp; DOCUMENT FORENSICS")}
      <div class="body-stack">
        <div class="sec-banner">
          <h2>Generation 3 NFC Card Cryptography &amp; 365nm UV Box/Paper Checks</h2>
          <p class="lead">Fake warranty cards routinely pair genuine watches from gray dealers or authenticate high-end superclones. Audit all physical &amp; electronic signals:</p>
        </div>

        <table>
          <colgroup><col style="width:26%;"><col style="width:37%;"><col style="width:37%;"></colgroup>
          <thead><tr><th>Document Security Layer</th><th>Genuine Rolex Paperwork (2020&ndash;Present &amp; Prior)</th><th>Counterfeit Card / Swapped Kit Indicator</th></tr></thead>
          <tbody>
            <tr><td><strong>High-Freq NFC Tap Chip</strong></td><td>Scanning new green card (mid-2020+) with smartphone NFC reader launches encrypted <span class="mono">rolex.com</span> serial link.</td><td>Dead blank plastic shell opening no URL, or redirecting to spoofed clone lookalike domains.</td></tr>
            <tr><td><strong>365nm Blacklight UV Check</strong></td><td>Exposes glowing security micro-fibers, hidden "ROLEX" green strips &amp; multi-color UV crests.</td><td>Card glows blank flat white/blue under UV or shows fuzzy inkjet raster halftone dots.</td></tr>
            <tr><td><strong>Thermo-Transfer Font</strong></td><td>Serial &amp; Reference 116500LN printed cleanly with crisp micro-embossed matte ribbon alignment.</td><td>Wrong font weight (standard Arial/Times), crooked adhesive strip sticker, or rubbed toner.</td></tr>
            <tr><td><strong>Legacy Green/Gold Card</strong></td><td>2007&ndash;2020 cards carry matching 3-digit Client Country Code (e.g. 010/170/888) &amp; AD stamp.</td><td>Unmatched AD dealer name vs printed country code (e.g. "Swiss AD" stamped on LC 888 HK card).</td></tr>
            <tr><td><strong>Missing Full-Set Penalty</strong></td><td>Complete Box + NFC Card + Green CosC Hang Tag + Booklets command full Tier-1 resale liquid price.</td><td>Watch without original card loses 10%&ndash;14% liquidity immediately (-$3,500 on modern Daytona).</td></tr>
          </tbody>
        </table>

        <div class="two-col">
          <div class="card">
            <h3>What "Box Only / Watch Only" Really Costs You</h3>
            <p style="margin:0 0 6px 0; font-size:9.8px;">Buying a modern watch without its original factory card exposes you to three financial costs:</p>
            <ul class="list-tight">
              <li><strong>Resale Friction:</strong> 65%+ retail collectors will only bid for "Full Set Box &amp; Papers" listings.</li>
              <li><strong>RSC Service Card Workaround:</strong> Even getting a Rolex Service Center overhaul warranty card ($1,250) later recovers less than half of the original guarantee card premium.</li>
              <li><strong>Zero-Factory Theft Clearance Risk:</strong> Harder to document first-sale lineage without original AD sales receipt.</li>
            </ul>
          </div>
          <div class="card-white">
            <h3>Accessories Weight &amp; Serial Verification</h3>
            <div style="display:flex; flex-direction:column; gap:7px;">
              <div class="step-row"><span><strong>1. White Serial Barcode Tag:</strong> Should match 8-char case serial &amp; dial style suffix (rare collector plus).</span><span class="badge badge-gold">+$600 VALUE</span></div>
              <div class="step-row"><span><strong>2. Green Chronometer Hang Tag:</strong> 5-year warranty hang tag style matching production year era.</span><span class="badge badge-ok">VERIFY ERA</span></div>
              <div class="step-row"><span><strong>3. Translation &amp; Model Booklet:</strong> Check print date corner matches case era (&plusmn;12 months).</span><span class="badge badge-ok">ERA MATCH</span></div>
            </div>
          </div>
        </div>
      </div>
      {footer(8)}
    </div>
    """)

    # PAGE 9
    pages.append(f"""
    <div class="page">
      {header("SECTION 9 &bull; STOLEN ASSET REGISTRIES &amp; LEGAL TITLE PROTOCOL")}
      <div class="body-stack">
        <div class="sec-banner">
          <h2>Cross-Database Theft Clearance &amp; RSC Confiscation Indemnity</h2>
          <p class="lead">Rolex Service Centers retain authority to confiscate serialized pieces flagged stolen by insurers or police regardless of buyer good-faith purchase:</p>
        </div>

        <table>
          <colgroup><col style="width:27%;"><col style="width:25%;"><col style="width:48%;"></colgroup>
          <thead><tr><th>Registry / Title Database</th><th>Audit Verification Scope</th><th>Pre-Wire Clearance Mandate</th></tr></thead>
          <tbody>
            <tr><td><strong>The Watch Register (London)</strong></td><td>350,000+ global stolen/lost watch serials.</td><td>Request formal PDF serial clearance certificate dated within 7 days of purchase wire.</td></tr>
            <tr><td><strong>Enquirus Global Loss DB</strong></td><td>Luxury horology &amp; insurer loss network.</td><td>Run exact 8-character case serial to verify zero active theft or insurance payout lock.</td></tr>
            <tr><td><strong>Art Loss Register / INTERPOL</strong></td><td>Cross-border felony asset clearance.</td><td>Critical for vintage high-value pieces or cross-border gray dealer inventory swaps.</td></tr>
            <tr><td><strong>Corporate Dealer Sales Invoice</strong></td><td>Clear Merchant Title Warranty.</td><td>Require invoice line stating: &ldquo;Seller warrants unencumbered title &amp; full legal indemnity.&rdquo;</td></tr>
            <tr><td><strong>Customs / Import Duty Proof</strong></td><td>Cross-Border VAT / CBP Form 7501.</td><td>Confirm legal import tax clearance when sourcing across US / EU / HK borders to avoid seizure.</td></tr>
          </tbody>
        </table>

        <div class="two-col">
          <div class="card-crit">
            <h3 style="color:#dc2626;">The RSC Confiscation Trap Explained</h3>
            <p style="margin:0; font-size:10px;">If a watch was reported stolen 8 years ago and laundered through three private dealers, an unwitting buyer often learns the truth only when mailing the timepiece to a Geneva or Dallas Rolex Service Center for routine servicing &mdash; where the watch is flagged, held, and turned over to original insurers.</p>
          </div>
          <div class="card">
            <h3>Mandatory Dealer Title &amp; Buyback Clause</h3>
            <p style="margin:0 0 6px 0; font-size:9.8px;">Ensure your bill of sale explicitly specifies:</p>
            <div style="background:#ffffff; border:1px solid #cbd5e1; border-radius:6px; padding:9px; font-family:'JetBrains Mono', monospace; font-size:8.6px; color:#0f172a;">
              &ldquo;Dealer certifies serial #[MATCHED] is authentic Rolex manufacture with zero altered numbers and guarantees 100% lifetime title buyback if seized or flagged stolen.&rdquo;
            </div>
          </div>
        </div>

        <div class="card-ok">
          <h3 style="color:#059669;">Zero-Exception Wire Release Protocol</h3>
          <p style="margin:0; font-size:10px;">Never finalize a private-party or boutique wire above $10,000 without written corporate KYC verification (registered business tax ID, matching corporate bank account title, and clean Watch Register serial check).</p>
        </div>

        <div class="kpi-grid-3">
          <div class="kpi-box" style="padding:10px;"><div class="kpi-label">WATCH REGISTER DB</div><div class="kpi-val" style="font-size:15px; color:#059669;">350,000+</div><div class="kpi-sub">Lost / Stolen Serial Entries</div></div>
          <div class="kpi-box" style="padding:10px;"><div class="kpi-label">TITLE INDEMNITY TERM</div><div class="kpi-val" style="font-size:15px; color:#0284c7;">Lifetime</div><div class="kpi-sub">Written Corporate Invoice</div></div>
          <div class="kpi-box" style="padding:10px;"><div class="kpi-label">DISPUTE HOLD GATE</div><div class="kpi-val" style="font-size:15px; color:#b45309;">Pre-Wire</div><div class="kpi-sub">Zero Unbonded Transfers</div></div>
        </div>
      </div>
      {footer(9)}
    </div>
    """)

    # PAGE 10
    pages.append(f"""
    <div class="page">
      {header("SECTION 10 &bull; 10-POINT ESCROW CHECKLIST &amp; AUDIT CERTIFICATION")}
      <div class="body-stack">
        <div class="sec-banner">
          <h2>10-Point Risk-Free Escrow Verification &amp; Release Protocol</h2>
          <p class="lead">Execute every checkpoint in order before authorizing final escrow release within your 72-hour physical inspection window:</p>
        </div>

        <div style="display:flex; flex-direction:column; gap:5.5px;">
          <div class="step-row"><span><strong>1. Escrow Protection Mandate:</strong> Route funds solely via Chrono24 Escrow or Escrow.com &mdash; zero unbonded personal wires.</span><span class="badge badge-ok">MANDATORY</span></div>
          <div class="step-row"><span><strong>2. Seller Corporate KYC Audit:</strong> Confirm business tax registration, physical storefront address, and bank beneficiary match.</span><span class="badge badge-ok">MANDATORY</span></div>
          <div class="step-row"><span><strong>3. Live Random Time Video:</strong> Verify live video showing hands set to requested exact minute/date beside watch.</span><span class="badge badge-ok">MANDATORY</span></div>
          <div class="step-row"><span><strong>4. Serial &amp; Invoice Lock:</strong> Match 6 o'clock rehaut serial with corporate sales invoice and registry check certificate.</span><span class="badge badge-ok">MANDATORY</span></div>
          <div class="step-row"><span><strong>5. Armored Insured Transit:</strong> Require Ferrari Logistics, Malca-Amit, Brink&rsquo;s, or ParcelPro declared value delivery.</span><span class="badge badge-ok">MANDATORY</span></div>
          <div class="step-row"><span><strong>6. Continuous 4K Unboxing Take:</strong> Record sealed box labels, tamper tape, serial engraving, and chrono actuation unbroken.</span><span class="badge badge-ok">MANDATORY</span></div>
          <div class="step-row"><span><strong>7. Witschi Acoustic Timing Test:</strong> Bench check full wind amplitude (&gt;270&deg; target / check overhaul drop), -2/+2s/d rate, &lt;0.3ms beat.</span><span class="badge badge-ok">MANDATORY</span></div>
          <div class="step-row"><span><strong>8. Loupe &amp; Caseback Verification:</strong> Independent watchmaker confirms blue Parachrom coil, Microstella screws, 7-dot LEC.</span><span class="badge badge-ok">MANDATORY</span></div>
          <div class="step-row"><span><strong>9. Stolen Registry Clearance:</strong> Verify PDF certificates from The Watch Register &amp; Enquirus before final payout.</span><span class="badge badge-ok">MANDATORY</span></div>
          <div class="step-row"><span><strong>10. 72-Hour Escrow Final Payout:</strong> Authorize escrow fund release only after Gates 1&ndash;9 pass independent physical inspection.</span><span class="badge badge-ok">MANDATORY</span></div>
        </div>

        <div class="card">
          <h3>Final Buyer Release Sign-Off Verification Sheet</h3>
          <table style="font-size:9.8px;">
            <thead><tr><th>Inspection Gate</th><th>Sign-Off Party</th><th>Evidence Artifact</th><th>Target Gate</th></tr></thead>
            <tbody>
              <tr><td>Caseback &amp; Parachrom Inspection</td><td>Independent Watchmaker</td><td>High-res movement bridge &amp; Witschi slip</td><td><span class="badge badge-warn">VERIFY PRE-RELEASE</span></td></tr>
              <tr><td>Theft &amp; Enquirus Serial Check</td><td>The Watch Register / AD</td><td>Dated PDF serial certificate matching rehaut</td><td><span class="badge badge-ok">MANDATORY CLEAN</span></td></tr>
            </tbody>
          </table>
        </div>

        <div class="card-ok" style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
          <div>
            <div style="font-weight:900; color:#059669; font-size:11.5px; margin-bottom:2px;">CHRONOSPEC AI &bull; INSTITUTIONAL 10-POINT SPECIMEN COMPLETE</div>
            <div class="mono" style="color:#0f172a; font-size:9px; font-weight:700;">RECOMMENDED COUNTER-OFFER TARGET: $26,100 USD (CONDITIONAL ON WATCHMAKER OPENING)</div>
            <div class="mono" style="color:#64748b; font-size:8px; margin-top:2px;">ENGINE: CHRONOSPEC-V4.2 &bull; SHA-256 INTEGRITY: 9F4C81A2E57B304D12A99E30C87D4B16</div>
          </div>
          <span class="badge badge-gold" style="font-size:9px; padding:6px 10px;">SPECIMEN APPROVED</span>
        </div>
      </div>
      {footer(10)}
    </div>
    """)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>ChronoSpec AI - Horological Forensic Dossier (10 Pages)</title>
<style>{CSS}</style>
</head>
<body>
{"".join(pages)}
</body>
</html>"""


def build_pdf(output_path: Path):
    html_path = ROOT / "engine" / "_tmp_chrono_dossier.html"
    html_path.write_text(build_html(), encoding="utf-8")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            EDGE_BIN,
            "--headless",
            "--disable-gpu",
            f"--print-to-pdf={output_path.resolve()}",
            "--no-pdf-header-footer",
            str(html_path.resolve()),
        ],
        check=True,
    )
    html_path.unlink(missing_ok=True)
    print(f"[+] Built {output_path} ({output_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main_pdf = ROOT / "sample_chronospec_dossier.pdf"
    build_pdf(main_pdf)
    workspace_root = ROOT.parent
    for dst in [
        workspace_root / "hse-english-site" / "sample_chronospec_dossier.pdf",
        ROOT / "lib" / "pdfs" / "sample_chronospec_dossier.pdf",
        workspace_root / "lambospec-ai" / "lib" / "pdfs" / "sample_chronospec_dossier.pdf",
        workspace_root / "cabinetscan" / "lib" / "pdfs" / "sample_chronospec_dossier.pdf",
    ]:
        if dst.parent.exists():
            shutil.copy2(main_pdf, dst)
            print(f"  -> Synced to {dst}")
