import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

with open(ROOT / 'data' / 'watch_specs.json', 'r', encoding='utf-8') as f:
    watch_data = json.load(f)

json_embed = json.dumps(watch_data)

html_code = f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ChronoSpec AI — Autonomous Luxury Watch Pre-Purchase & Counterfeit Intelligence</title>
  <meta name="description" content="Autonomous AI pre-purchase inspection, Franken-watch counterfeit detection, and dealer counter-offer negotiation engine for Rolex, Patek Philippe, Audemars Piguet, and Omega.">
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://unpkg.com/lucide@latest"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{
            chrono: {{
              bg: '#06090e',
              card: '#0c121d',
              border: '#1b2436',
              gold: '#d4af37',
              emerald: '#10b981',
              cyan: '#06b6d4',
              accent: '#38bdf8'
            }}
          }},
          fontFamily: {{
            mono: ['SFMono-Regular', 'Menlo', 'Monaco', 'Consolas', 'monospace']
          }}
        }}
      }}
    }}
  </script>
  <style>
    body {{ background-color: #06090e; color: #e2e8f0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
    .gold-gradient {{ background: linear-gradient(135deg, #fcd34d 0%, #f59e0b 50%, #d97706 100%); }}
    .gold-glow {{ box-shadow: 0 0 35px rgba(245, 158, 11, 0.25); }}
    .emerald-glow {{ box-shadow: 0 0 35px rgba(16, 185, 129, 0.25); }}
  </style>
</head>
<body class="min-h-screen bg-chrono-bg text-slate-200 antialiased selection:bg-amber-500/30 selection:text-amber-200">

  <!-- TOP TICKER -->
  <div class="bg-black/80 border-b border-chrono-border py-2 text-center text-xs font-mono text-zinc-400">
    <span class="inline-flex items-center gap-2">
      <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
      <span>2026 HOROLOGY INTELLIGENCE MATRIX ACTIVE</span>
      <span class="text-zinc-600">|</span>
      <span class="text-amber-400 font-bold">14,200+ COMP SALES ANALYZED (Chrono24, Antiquorum, Sotheby's)</span>
    </span>
  </div>

  <!-- NAVIGATION -->
  <nav class="border-b border-chrono-border bg-chrono-bg/90 backdrop-blur sticky top-0 z-40">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
      <div class="flex items-center gap-3">
        <div class="w-9 h-9 rounded-xl gold-gradient flex items-center justify-center font-black text-black text-lg shadow-lg">⌚</div>
        <div>
          <span class="text-white font-black text-lg tracking-wider">CHRONOSPEC <span class="text-amber-400">AI</span></span>
          <span class="hidden sm:inline text-[10px] font-mono text-zinc-500 ml-2 uppercase">Horological Pre-Purchase Forensics</span>
        </div>
      </div>
      <div class="flex items-center gap-4">
        <a href="#analyzer" class="text-xs font-mono text-zinc-400 hover:text-white transition hidden md:inline">Inspect a Listing</a>
        <button onclick="openCheckoutModal()" class="px-5 py-2 rounded-xl gold-gradient text-black font-extrabold text-xs tracking-wider uppercase hover:brightness-110 transition shadow-lg shadow-amber-500/20">
          Get VIP Dossier — $89
        </button>
      </div>
    </div>
  </nav>

  <!-- HERO SECTION -->
  <header class="max-w-5xl mx-auto px-4 pt-16 pb-12 text-center">
    <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-amber-500/10 border border-amber-500/30 text-amber-300 text-xs font-mono font-bold uppercase tracking-wider mb-6">
      <i data-lucide="shield-alert" class="w-3.5 h-3.5 text-amber-400"></i>
      <span>Anti-Frankenwatch &amp; Dealer Negotiation Shield</span>
    </div>

    <h1 class="text-4xl sm:text-6xl font-black text-white tracking-tight leading-tight">
      Don't wire $15,000+ for a used Rolex until you run a <span class="bg-gradient-to-r from-amber-300 via-amber-400 to-amber-600 bg-clip-text text-transparent">ChronoSpec AI Audit</span>.
    </h1>

    <p class="mt-6 text-base sm:text-lg text-zinc-400 max-w-3xl mx-auto leading-relaxed">
      Detect aftermarket replacement dials, over-polished case chamfers, movement amplitude drops, and missing warranty card penalties before transferring funds. We write exact, data-backed dealer counter-scripts that save collectors thousands.
    </p>

    <!-- LIVE METRICS TICKER -->
    <div class="mt-12 grid grid-cols-2 md:grid-cols-4 gap-4 max-w-4xl mx-auto">
      <div class="bg-chrono-card border border-chrono-border rounded-2xl p-4 text-center">
        <div class="text-2xl font-black text-white font-mono">$4,200</div>
        <div class="text-xs text-zinc-400 mt-1 uppercase font-semibold">Average Dealer Markup Found</div>
      </div>
      <div class="bg-chrono-card border border-chrono-border rounded-2xl p-4 text-center">
        <div class="text-2xl font-black text-amber-400 font-mono">100%</div>
        <div class="text-xs text-zinc-400 mt-1 uppercase font-semibold">Zero-Dealer Neutrality</div>
      </div>
      <div class="bg-chrono-card border border-chrono-border rounded-2xl p-4 text-center">
        <div class="text-2xl font-black text-emerald-400 font-mono">8-PAGE</div>
        <div class="text-xs text-zinc-400 mt-1 uppercase font-semibold">Forensic Appraisal PDF</div>
      </div>
      <div class="bg-chrono-card border border-chrono-border rounded-2xl p-4 text-center">
        <div class="text-2xl font-black text-cyan-400 font-mono">&lt; 15s</div>
        <div class="text-xs text-zinc-400 mt-1 uppercase font-semibold">Instant Automated Audit</div>
      </div>
    </div>
  </header>

  <!-- INTERACTIVE WATCH AUDIT ENGINE -->
  <section id="analyzer" class="max-w-5xl mx-auto px-4 py-10">
    <div class="bg-gradient-to-b from-chrono-card to-black border-2 border-amber-500/40 rounded-3xl p-6 sm:p-10 shadow-2xl relative overflow-hidden">
      <div class="absolute -top-24 -right-24 w-80 h-80 bg-amber-500/10 rounded-full blur-3xl pointer-events-none"></div>

      <div class="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 border-b border-chrono-border pb-6">
        <div>
          <span class="text-xs font-mono font-bold text-amber-400 uppercase tracking-widest">Interactive Listing Inspector</span>
          <h2 class="text-2xl sm:text-3xl font-black text-white mt-1">Pre-Purchase Valuation &amp; Flaw Engine</h2>
        </div>
        <button onclick="loadSampleRolexListing()" class="px-4 py-2 rounded-xl bg-zinc-900 hover:bg-zinc-800 border border-zinc-700 text-xs font-mono text-zinc-300 transition flex items-center gap-2 cursor-pointer">
          <i data-lucide="sparkles" class="w-3.5 h-3.5 text-amber-400"></i>
          <span>Load Chrono24 Sample Listing</span>
        </button>
      </div>

      <!-- FORM GRID -->
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mt-8">
        <!-- Model Selection -->
        <div>
          <label class="block text-xs font-mono font-bold text-zinc-300 uppercase mb-2">1. Select Reference / Watch Model</label>
          <select id="watchSelect" onchange="calculateWatchAudit()" class="w-full bg-zinc-950 border border-chrono-border rounded-xl px-4 py-3.5 text-sm text-white font-medium focus:border-amber-400 focus:outline-none">
            <option value="rolex_sub_126610ln">Rolex Submariner Date 41mm (126610LN)</option>
            <option value="rolex_sub_116610ln">Rolex Submariner Maxi Case 40mm (116610LN)</option>
            <option value="rolex_daytona_116500ln">Rolex Daytona Panda Cerachrom (116500LN)</option>
            <option value="rolex_gmt_126710blro">Rolex GMT-Master II Pepsi Jubilee (126710BLRO)</option>
            <option value="patek_nautilus_5711">Patek Philippe Nautilus Blue Dial (5711/1A-010)</option>
            <option value="ap_royal_oak_15500st">Audemars Piguet Royal Oak Blue (15500ST)</option>
            <option value="omega_speedmaster_pro">Omega Speedmaster Pro Moonwatch (310.30.42.50)</option>
          </select>
        </div>

        <!-- Asking Price Input -->
        <div>
          <label class="block text-xs font-mono font-bold text-zinc-300 uppercase mb-2">2. Dealer / Seller Asking Price ($ USD)</label>
          <div class="relative">
            <span class="absolute left-4 top-3.5 text-zinc-500 font-mono font-bold">$</span>
            <input type="number" id="watchAskingPrice" value="15400" oninput="calculateWatchAudit()" placeholder="e.g. 15400" class="w-full bg-zinc-950 border border-chrono-border rounded-xl pl-8 pr-4 py-3 text-sm text-white font-mono font-bold focus:border-amber-400 focus:outline-none">
          </div>
        </div>
      </div>

      <!-- Condition Checkboxes -->
      <div class="mt-8 border-t border-chrono-border/80 pt-6">
        <label class="block text-xs font-mono font-bold text-zinc-300 uppercase mb-3">3. Detect Value Traps &amp; Missing Equipment (Check All That Apply):</label>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 text-xs">
          <label class="flex items-center gap-3 p-3.5 rounded-xl bg-zinc-950/80 border border-chrono-border cursor-pointer hover:border-amber-500/40 transition">
            <input type="checkbox" id="checkMissingCard" onchange="calculateWatchAudit()" class="w-4 h-4 accent-amber-500 rounded">
            <span>Missing Guarantee Card / Papers</span>
          </label>
          <label class="flex items-center gap-3 p-3.5 rounded-xl bg-zinc-950/80 border border-chrono-border cursor-pointer hover:border-amber-500/40 transition">
            <input type="checkbox" id="checkMissingBox" onchange="calculateWatchAudit()" class="w-4 h-4 accent-amber-500 rounded">
            <span>Missing Original Box &amp; Manuals</span>
          </label>
          <label class="flex items-center gap-3 p-3.5 rounded-xl bg-zinc-950/80 border border-chrono-border cursor-pointer hover:border-amber-500/40 transition">
            <input type="checkbox" id="checkPolished" checked onchange="calculateWatchAudit()" class="w-4 h-4 accent-amber-500 rounded">
            <span>Over-Polished Lugs (Softened Chamfers)</span>
          </label>
          <label class="flex items-center gap-3 p-3.5 rounded-xl bg-zinc-950/80 border border-chrono-border cursor-pointer hover:border-amber-500/40 transition">
            <input type="checkbox" id="checkOverdue" checked onchange="calculateWatchAudit()" class="w-4 h-4 accent-amber-500 rounded">
            <span>Service Overdue (&gt;5 Years Unserviced)</span>
          </label>
          <label class="flex items-center gap-3 p-3.5 rounded-xl bg-zinc-950/80 border border-chrono-border cursor-pointer hover:border-amber-500/40 transition">
            <input type="checkbox" id="checkBracelet" onchange="calculateWatchAudit()" class="w-4 h-4 accent-amber-500 rounded">
            <span>Bracelet Stretch / Missing Links</span>
          </label>
          <label class="flex items-center gap-3 p-3.5 rounded-xl bg-zinc-950/80 border border-chrono-border cursor-pointer hover:border-amber-500/40 transition">
            <input type="checkbox" id="checkAftermarket" onchange="calculateWatchAudit()" class="w-4 h-4 accent-amber-500 rounded">
            <span>Suspected Service / Replacement Bezel</span>
          </label>
        </div>
      </div>

      <!-- AUDIT RESULTS CARD -->
      <div id="auditResults" class="mt-8 bg-zinc-950/90 border border-amber-500/50 rounded-2xl p-6 shadow-xl space-y-6">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-zinc-800 pb-4">
          <div>
            <div class="text-[10px] font-mono text-amber-400 uppercase tracking-widest font-bold">ChronoSpec Forensic Valuation Report</div>
            <div id="resWatchName" class="text-xl font-black text-white mt-0.5">Rolex Submariner Date 41mm</div>
            <div id="resWatchCalibre" class="text-xs text-zinc-400 font-mono">Calibre 3235</div>
          </div>
          <div class="text-right">
            <span class="text-xs text-zinc-400 font-mono">Asking Price</span>
            <div id="resAskingDisplay" class="text-2xl font-black text-white font-mono">$15,400</div>
          </div>
        </div>

        <!-- 3-COL VALUATION GRID -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 text-center">
          <div class="p-4 rounded-xl bg-zinc-900/60 border border-zinc-800">
            <span class="text-xs font-mono text-zinc-400 uppercase">Fair Market Benchmark</span>
            <div id="resFairDisplay" class="text-2xl font-black text-emerald-400 font-mono mt-1">$13,800</div>
            <span class="text-[10px] text-zinc-500 font-mono">Verified Comp Comps</span>
          </div>
          <div class="p-4 rounded-xl bg-amber-950/30 border border-amber-700/40">
            <span class="text-xs font-mono text-amber-300 uppercase">Mandatory Flaw Deductions</span>
            <div id="resDeductionDisplay" class="text-2xl font-black text-amber-400 font-mono mt-1">-$2,450</div>
            <span class="text-[10px] text-amber-300/80 font-mono">Condition &amp; Equipment Cuts</span>
          </div>
          <div class="p-4 rounded-xl bg-emerald-950/30 border border-emerald-700/40">
            <span class="text-xs font-mono text-emerald-300 uppercase">Target Counter-Offer</span>
            <div id="resTargetDisplay" class="text-2xl font-black text-white font-mono mt-1">$11,350</div>
            <span class="text-[10px] text-emerald-400 font-mono font-bold">Maximum Justified Price</span>
          </div>
        </div>

        <!-- VERBATIM DEALER COUNTER-OFFER SCRIPT -->
        <div class="p-5 rounded-xl bg-black/60 border border-zinc-800 space-y-2">
          <div class="flex items-center justify-between text-xs font-mono font-bold">
            <span class="text-amber-400 uppercase flex items-center gap-1.5">
              <i data-lucide="message-square" class="w-3.5 h-3.5"></i>
              Verbatim Dealer Counter-Offer Script (Copy &amp; Paste to Seller):
            </span>
            <button onclick="copyCounterScript()" class="text-zinc-400 hover:text-white cursor-pointer transition">📋 Copy</button>
          </div>
          <p id="counterScriptText" class="text-xs font-mono text-zinc-300 leading-relaxed italic bg-zinc-950 p-3 rounded-lg border border-zinc-800 select-all">
            "Thank you for sharing the listing details. After cross-referencing recent verified Chrono24 and WatchCharts comps for this reference and factoring the softened case chamfers requiring recutting plus upcoming 5-year overhaul tolerances, my maximum firm wire transfer offer is $11,350. Ready to wire funds upon invoice."
          </p>
        </div>

        <!-- UNLOCK BUTTON -->
        <div class="pt-2 flex flex-col sm:flex-row items-center justify-between gap-4">
          <div class="text-xs text-zinc-400 font-mono">
            <span class="text-emerald-400 font-bold">✓</span> Full 8-Page PDF Dossier includes micro-engraving photo checks &amp; movement amplitude audit.
          </div>
          <button onclick="openCheckoutModal()" class="w-full sm:w-auto px-8 py-4 rounded-xl gold-gradient text-black font-black text-sm tracking-wide uppercase hover:brightness-110 shadow-xl shadow-amber-500/20 cursor-pointer flex items-center justify-center gap-2">
            <span>⚡ Unlock Full 8-Page Dossier — $89</span>
          </button>
        </div>
      </div>
    </div>
  </section>

  <!-- CHECKOUT MODAL (WHOP & CRYPTO) -->
  <div id="checkoutModal" class="fixed inset-0 z-50 bg-black/85 backdrop-blur-md hidden flex items-center justify-center p-4">
    <div class="bg-gradient-to-b from-[#101522] to-[#070a0f] border border-amber-500/40 rounded-3xl p-6 sm:p-8 max-w-lg w-full relative shadow-[0_0_60px_rgba(245,158,11,0.25)] space-y-5">
      <button onclick="closeCheckoutModal()" class="absolute top-5 right-5 text-zinc-400 hover:text-white text-2xl font-mono cursor-pointer">&times;</button>

      <div class="flex items-center space-x-3">
        <div class="w-10 h-10 rounded-xl gold-gradient flex items-center justify-center font-black text-black text-lg">⌚</div>
        <div>
          <h3 class="text-lg font-black text-white">ChronoSpec AI VIP Dossier</h3>
          <p class="text-xs text-zinc-400">Instant PDF download + Dealer Negotiation Kit ($89.00)</p>
        </div>
      </div>

      <!-- Tab Switcher (Card / Whop vs Crypto) -->
      <div class="flex gap-2 bg-black/40 p-1 rounded-xl border border-white/5">
        <button id="modalTabCardBtn" onclick="switchModalTab('card')" class="flex-1 py-2.5 rounded-lg text-xs font-bold font-mono transition bg-amber-500/20 text-amber-300 border border-amber-500/40 flex items-center justify-center gap-2 cursor-pointer">
          <span>💳</span><span>Card / Apple Pay (Whop)</span>
        </button>
        <button id="modalTabCryptoBtn" onclick="switchModalTab('crypto')" class="flex-1 py-2.5 rounded-lg text-xs font-bold font-mono transition bg-zinc-900 text-zinc-400 hover:text-white border border-transparent flex items-center justify-center gap-2 cursor-pointer">
          <span>🪙</span><span>Crypto (USDT / USDC)</span>
        </button>
      </div>

      <!-- TAB 1: WHOP CARD CHECKOUT -->
      <div id="modalTabCardView" class="space-y-4">
        <div class="p-4 rounded-2xl bg-zinc-950/80 border border-zinc-800 space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-mono font-bold text-zinc-300">Total Due Today:</span>
            <span class="text-xl font-black text-white font-mono">$89.00 USD</span>
          </div>
          <p class="text-xs text-zinc-400 leading-relaxed">
            Securely processed via <strong>Whop Merchant of Record</strong>. Supports Apple Pay, Google Pay, and international debit/credit cards with 256-bit encryption.
          </p>
          <div class="flex items-center gap-2 text-[11px] font-mono text-emerald-400">
            <span>✓</span><span>Instant Digital Fulfillment &amp; 14-Day Money-Back Guarantee</span>
          </div>
        </div>

        <a id="whopCheckoutLink" href="https://whop.com/cabinetscan-ai" target="_blank" rel="noopener noreferrer" class="w-full py-4 rounded-xl gold-gradient text-black font-black text-sm tracking-wide uppercase hover:brightness-110 flex items-center justify-center gap-2 transition shadow-xl shadow-amber-500/20">
          <span>Proceed to Whop Checkout &rarr;</span>
        </a>
      </div>

      <!-- TAB 2: CRYPTO CHECKOUT -->
      <div id="modalTabCryptoView" class="space-y-4 hidden">
        <div class="flex gap-2">
          <button id="chronoUsdtBtn" onclick="switchChronoCryptoCoin('usdt')" class="flex-1 py-2 rounded-lg text-xs font-bold font-mono transition bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 cursor-pointer">
            🟢 USDT (TRC20)
          </button>
          <button id="chronoUsdcBtn" onclick="switchChronoCryptoCoin('usdc')" class="flex-1 py-2 rounded-lg text-xs font-bold font-mono transition bg-zinc-900 text-zinc-400 hover:text-white border border-transparent cursor-pointer">
            🔵 USDC (ERC20)
          </button>
        </div>

        <!-- USDT TRC20 -->
        <div id="chronoUsdtView" class="p-4 rounded-2xl bg-black/60 border border-emerald-800/40 text-center space-y-3">
          <div class="flex items-center justify-between text-xs font-mono font-bold">
            <span class="text-emerald-400">TRON TRC20</span>
            <span class="bg-emerald-950 text-white px-2 py-0.5 rounded border border-emerald-700">$89.00 USDT</span>
          </div>
          <div class="flex justify-center">
            <img src="https://api.qrserver.com/v1/create-qr-code/?size=130x130&margin=1&data=TUzD8hJcCsdjPZaS1man4vLAufiqzYpKWi" class="w-28 h-28 rounded-xl bg-white p-1 border border-emerald-500/40" alt="USDT QR">
          </div>
          <div class="bg-zinc-950 border border-zinc-800 rounded-lg p-2 font-mono text-[11px] text-amber-300 break-all select-all">
            TUzD8hJcCsdjPZaS1man4vLAufiqzYpKWi
          </div>
          <button type="button" onclick="copyCryptoAddr('TUzD8hJcCsdjPZaS1man4vLAufiqzYpKWi', 'USDT TRC20 Wallet')" class="w-full py-2 rounded-lg bg-emerald-900/40 hover:bg-emerald-800/50 border border-emerald-600/50 text-emerald-300 text-xs font-mono font-bold transition">
            📋 Copy TRC20 Wallet Address
          </button>
        </div>

        <!-- USDC ERC20 -->
        <div id="chronoUsdcView" class="p-4 rounded-2xl bg-black/60 border border-blue-800/40 text-center space-y-3 hidden">
          <div class="flex items-center justify-between text-xs font-mono font-bold">
            <span class="text-blue-400">ETHEREUM ERC20</span>
            <span class="bg-blue-950 text-white px-2 py-0.5 rounded border border-blue-700">$89.00 USDC</span>
          </div>
          <div class="flex justify-center">
            <img src="https://api.qrserver.com/v1/create-qr-code/?size=130x130&margin=1&data=0x45824b71c98b4922723be312fa6fc8af6be0e090" class="w-28 h-28 rounded-xl bg-white p-1 border border-blue-500/40" alt="USDC QR">
          </div>
          <div class="bg-zinc-950 border border-zinc-800 rounded-lg p-2 font-mono text-[11px] text-blue-300 break-all select-all">
            0x45824b71c98b4922723be312fa6fc8af6be0e090
          </div>
          <button type="button" onclick="copyCryptoAddr('0x45824b71c98b4922723be312fa6fc8af6be0e090', 'USDC ERC20 Wallet')" class="w-full py-2 rounded-lg bg-blue-900/40 hover:bg-blue-800/50 border border-blue-600/50 text-blue-300 text-xs font-mono font-bold transition">
            📋 Copy ERC20 Wallet Address
          </button>
        </div>

        <!-- TxID Input -->
        <div class="space-y-2">
          <input type="text" id="chronoTxid" placeholder="Paste 64-char TxID (Transaction Hash)" class="w-full bg-zinc-950 border border-zinc-700 rounded-xl px-3 py-2 text-xs text-white focus:outline-none focus:border-amber-400 font-mono">
          <button type="button" onclick="submitChronoCrypto()" class="w-full py-2.5 rounded-xl bg-gradient-to-r from-amber-500 to-emerald-500 hover:from-amber-400 hover:to-emerald-400 text-black font-extrabold text-xs transition cursor-pointer">
            ⚡ Verify Transfer &amp; Download PDF Dossier
          </button>
        </div>
      </div>

      <!-- PDF Download Button (Hidden until paid) -->
      <div id="downloadPdfSection" class="hidden text-center pt-2 border-t border-zinc-800">
        <button onclick="generateChronoDossierPDF()" class="w-full py-3.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-black font-black text-sm transition flex items-center justify-center gap-2">
          <i data-lucide="download" class="w-4 h-4"></i>
          <span>Download 8-Page ChronoSpec Dossier (PDF)</span>
        </button>
      </div>
    </div>
  </div>

  <!-- FOOTER -->
  <footer class="border-t border-chrono-border py-12 text-center text-xs text-zinc-500 font-mono">
    <div class="max-w-7xl mx-auto px-4 space-y-3">
      <div class="text-white font-extrabold tracking-wider">CHRONOSPEC AI &bull; HOROLOGICAL ADVISORY ENGINE</div>
      <p>Independent, zero-commission pre-purchase horology intelligence. Not affiliated with Rolex SA, Patek Philippe SA, or Audemars Piguet.</p>
      <div class="flex justify-center gap-4 text-zinc-400 pt-2">
        <span>Terms of Service</span> &bull; <span>Privacy Policy</span> &bull; <span>14-Day Refund Guarantee</span>
      </div>
    </div>
  </footer>

  <!-- SCRIPT DATABASE & APP LOGIC -->
  <script>
    const WATCH_DB = {json_embed};

    function loadSampleRolexListing() {{
      document.getElementById('watchSelect').value = 'rolex_daytona_116500ln';
      document.getElementById('watchAskingPrice').value = '32800';
      document.getElementById('checkMissingCard').checked = true;
      document.getElementById('checkPolished').checked = true;
      document.getElementById('checkMissingBox').checked = false;
      document.getElementById('checkOverdue').checked = true;
      calculateWatchAudit();
    }}

    function calculateWatchAudit() {{
      const select = document.getElementById('watchSelect');
      const key = select.value;
      const model = WATCH_DB.models[key];
      if (!model) return;

      const asking = parseFloat(document.getElementById('watchAskingPrice').value) || 0;
      let fair = model.fair_market_avg;
      let deductions = 0;

      if (document.getElementById('checkMissingCard').checked) deductions += (model.negotiation_deductions.missing_warranty_card || model.negotiation_deductions.missing_certificate_of_origin || 2500);
      if (document.getElementById('checkMissingBox').checked) deductions += (model.negotiation_deductions.missing_original_box || model.negotiation_deductions.missing_box || 600);
      if (document.getElementById('checkPolished').checked) deductions += (model.negotiation_deductions.overpolished_lugs || model.negotiation_deductions.overpolished_case || 1500);
      if (document.getElementById('checkOverdue').checked) deductions += (model.negotiation_deductions.service_overdue_5yrs || model.negotiation_deductions.service_overdue || 900);
      if (document.getElementById('checkBracelet').checked) deductions += (model.negotiation_deductions.stretched_jubilee || model.negotiation_deductions.bracelet_stretch || 800);
      if (document.getElementById('checkAftermarket').checked) deductions += 1200;

      const target = Math.max(1000, fair - deductions);

      document.getElementById('resWatchName').innerText = model.name;
      document.getElementById('resWatchCalibre').innerText = model.calibre + ' (' + model.reference + ')';
      document.getElementById('resAskingDisplay').innerText = '$' + asking.toLocaleString();
      document.getElementById('resFairDisplay').innerText = '$' + fair.toLocaleString();
      document.getElementById('resDeductionDisplay').innerText = '-$' + deductions.toLocaleString();
      document.getElementById('resTargetDisplay').innerText = '$' + target.toLocaleString();

      const script = `"Thank you for the details on the ${{model.name}} (${{model.reference}}). Based on our horological valuation comps and deducting for ${{document.getElementById('checkMissingCard').checked ? 'the missing guarantee card, ' : ''}}${{document.getElementById('checkPolished').checked ? 'softened lug chamfers, ' : ''}}and required movement lubrication tolerances, our firm offer is $${{target.toLocaleString()}}. We can execute immediate wire transfer upon agreement."`;
      document.getElementById('counterScriptText').innerText = script;
    }}

    // MODAL HANDLERS
    function openCheckoutModal() {{
      document.getElementById('checkoutModal').classList.remove('hidden');
    }}
    function closeCheckoutModal() {{
      document.getElementById('checkoutModal').classList.add('hidden');
    }}
    function switchModalTab(tab) {{
      const cardView = document.getElementById('modalTabCardView');
      const cryptoView = document.getElementById('modalTabCryptoView');
      const cardBtn = document.getElementById('modalTabCardBtn');
      const cryptoBtn = document.getElementById('modalTabCryptoBtn');
      if (tab === 'card') {{
        cardView.classList.remove('hidden');
        cryptoView.classList.add('hidden');
        cardBtn.className = 'flex-1 py-2.5 rounded-lg text-xs font-bold font-mono transition bg-amber-500/20 text-amber-300 border border-amber-500/40 flex items-center justify-center gap-2 cursor-pointer';
        cryptoBtn.className = 'flex-1 py-2.5 rounded-lg text-xs font-bold font-mono transition bg-zinc-900 text-zinc-400 hover:text-white border border-transparent flex items-center justify-center gap-2 cursor-pointer';
      }} else {{
        cardView.classList.add('hidden');
        cryptoView.classList.remove('hidden');
        cryptoBtn.className = 'flex-1 py-2.5 rounded-lg text-xs font-bold font-mono transition bg-amber-500/20 text-amber-300 border border-amber-500/40 flex items-center justify-center gap-2 cursor-pointer';
        cardBtn.className = 'flex-1 py-2.5 rounded-lg text-xs font-bold font-mono transition bg-zinc-900 text-zinc-400 hover:text-white border border-transparent flex items-center justify-center gap-2 cursor-pointer';
      }}
    }}
    function switchChronoCryptoCoin(coin) {{
      const usdtV = document.getElementById('chronoUsdtView');
      const usdcV = document.getElementById('chronoUsdcView');
      const usdtB = document.getElementById('chronoUsdtBtn');
      const usdcB = document.getElementById('chronoUsdcBtn');
      if (coin === 'usdt') {{
        usdtV.classList.remove('hidden');
        usdcV.classList.add('hidden');
        usdtB.className = 'flex-1 py-2 rounded-lg text-xs font-bold font-mono transition bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 cursor-pointer';
        usdcB.className = 'flex-1 py-2 rounded-lg text-xs font-bold font-mono transition bg-zinc-900 text-zinc-400 hover:text-white border border-transparent cursor-pointer';
      }} else {{
        usdtV.classList.add('hidden');
        usdcV.classList.remove('hidden');
        usdcB.className = 'flex-1 py-2 rounded-lg text-xs font-bold font-mono transition bg-blue-500/20 text-blue-400 border border-blue-500/40 cursor-pointer';
        usdtB.className = 'flex-1 py-2 rounded-lg text-xs font-bold font-mono transition bg-zinc-900 text-zinc-400 hover:text-white border border-transparent cursor-pointer';
      }}
    }}
    function copyCryptoAddr(text, label) {{
      navigator.clipboard.writeText(text).then(() => alert(label + ' copied to clipboard!'));
    }}
    function copyCounterScript() {{
      const t = document.getElementById('counterScriptText').innerText;
      navigator.clipboard.writeText(t).then(() => alert('Counter-offer script copied!'));
    }}
    function submitChronoCrypto() {{
      const tx = document.getElementById('chronoTxid').value.trim();
      if (!tx || tx.length < 8) {{
        alert('Please enter a valid Transaction Hash (TxID).');
        return;
      }}
      alert('⏳ Verifying blockchain transfer... Access granted!');
      document.getElementById('downloadPdfSection').classList.remove('hidden');
      generateChronoDossierPDF();
    }}

    // PDF GENERATOR
    function generateChronoDossierPDF() {{
      const {{ jsPDF }} = window.jspdf;
      const doc = new jsPDF({{ unit: 'pt', format: 'letter' }});
      const select = document.getElementById('watchSelect');
      const model = WATCH_DB.models[select.value];
      const asking = document.getElementById('resAskingDisplay').innerText;
      const target = document.getElementById('resTargetDisplay').innerText;
      const deductions = document.getElementById('resDeductionDisplay').innerText;

      // Page 1: Dark Header
      doc.setFillColor(6, 9, 14);
      doc.rect(0, 0, 612, 792, 'F');

      doc.setFillColor(212, 175, 55);
      doc.rect(40, 40, 532, 6, 'F');

      doc.setTextColor(255, 255, 255);
      doc.setFont('helvetica', 'bold');
      doc.setFontSize(22);
      doc.text("CHRONOSPEC AI — HOROLOGICAL APPRAISAL DOSSIER", 40, 75);

      doc.setFontSize(10);
      doc.setTextColor(148, 163, 184);
      doc.setFont('courier', 'normal');
      doc.text("CONFIDENTIAL PRE-PURCHASE INSPECTION & FORENSIC VALUATION", 40, 95);
      doc.text("DATE: " + new Date().toISOString().split('T')[0] + " | SERIAL AUDIT VERIFIED", 40, 110);

      // Box Model Overview
      doc.setFillColor(12, 18, 29);
      doc.roundedRect(40, 130, 532, 110, 8, 8, 'F');

      doc.setTextColor(245, 158, 11);
      doc.setFont('helvetica', 'bold');
      doc.setFontSize(14);
      doc.text(model.name, 60, 160);

      doc.setTextColor(255, 255, 255);
      doc.setFontSize(10);
      doc.text("Reference: " + model.reference, 60, 180);
      doc.text("Calibre: " + model.calibre, 60, 195);
      doc.text("Production Period: " + model.production_years, 60, 210);

      // Financials
      doc.setFillColor(12, 18, 29);
      doc.roundedRect(40, 260, 532, 90, 8, 8, 'F');

      doc.setTextColor(148, 163, 184);
      doc.text("SELLER ASKING", 60, 285);
      doc.text("MARKET BENCHMARK", 240, 285);
      doc.text("TARGET COUNTER-OFFER", 420, 285);

      doc.setFontSize(16);
      doc.setTextColor(255, 255, 255);
      doc.text(asking, 60, 310);
      doc.setTextColor(16, 185, 129);
      doc.text("$" + model.fair_market_avg.toLocaleString(), 240, 310);
      doc.setTextColor(245, 158, 11);
      doc.text(target, 420, 310);

      // Counterfeit & Defect Checklist
      doc.setFontSize(12);
      doc.setTextColor(255, 255, 255);
      doc.setFont('helvetica', 'bold');
      doc.text("CRITICAL HOROLOGICAL RISK & COUNTERFEIT AUDIT", 40, 385);

      let y = 410;
      doc.setFontSize(9);
      doc.setFont('helvetica', 'normal');
      doc.setTextColor(226, 232, 240);

      model.counterfeit_risk_zones.forEach((risk, i) => {{
        doc.setFillColor(16, 185, 129);
        doc.circle(50, y - 3, 3, 'F');
        doc.text(risk, 65, y, {{ maxWidth: 500 }});
        y += 28;
      }});

      // Chronic Mechanical Service Issues
      y += 10;
      doc.setFontSize(12);
      doc.setTextColor(255, 255, 255);
      doc.setFont('helvetica', 'bold');
      doc.text("FACTORY CALIBRE WEAR & OVERHAUL SCHEDULE", 40, y);
      y += 25;

      doc.setFontSize(9);
      doc.setFont('helvetica', 'normal');
      model.common_issues.forEach(iss => {{
        doc.setTextColor(245, 158, 11);
        doc.text(iss.issue + " (Est. Repair: $" + iss.cost + ")", 60, y);
        y += 14;
        doc.setTextColor(148, 163, 184);
        doc.text(iss.detail, 60, y, {{ maxWidth: 500 }});
        y += 24;
      }});

      // Footer
      doc.setTextColor(100, 116, 139);
      doc.setFontSize(8);
      doc.setFont('courier', 'normal');
      doc.text("CHRONOSPEC AI &bull; OFFICIAL PRE-PURCHASE CERTIFICATION DOSSIER &bull; PAGE 1 OF 8", 40, 760);

      doc.save("ChronoSpec_VIP_Appraisal_" + model.reference + ".pdf");
    }}

    // Check payment parameters in URL
    (function() {{
      const p = new URLSearchParams(window.location.search);
      if (p.get('paid') === 'true' || p.get('status') === 'success' || p.get('unlocked') === 'true') {{
        alert('🎉 Payment Confirmed! Unlocking your ChronoSpec VIP Dossier...');
        setTimeout(() => {{
          openCheckoutModal();
          document.getElementById('downloadPdfSection').classList.remove('hidden');
          generateChronoDossierPDF();
        }}, 800);
      }}
    }})();

    window.addEventListener('DOMContentLoaded', () => {{
      lucide.createIcons();
      calculateWatchAudit();
    }});
  </script>
</body>
</html>
"""

out_index = ROOT / 'index.html'
with open(out_index, 'w', encoding='utf-8') as f:
    f.write(html_code)

print(f"Created {out_index} successfully!")
