"""
Builds assets/market-header.svg: an animated trading-terminal banner for a
GitHub profile README.

- Scrolling candlestick chart with a 20-period moving average and volume
- Ticker tape across the top
- Name and tagline over the chart
- Real closing prices via yfinance when available, synthetic GBM data otherwise

GitHub strips JavaScript from READMEs, but CSS animations inside an SVG that is
embedded as an image still play, so everything here is pure SVG + CSS.

Run:  python scripts/make_header.py            (tries real data, falls back)
      python scripts/make_header.py --synthetic
"""

import argparse
import datetime as dt
import math
import random
from pathlib import Path

# ---------------------------------------------------------------- settings
NAME = "Sridhana Panneer Selvam"
TAGLINE = "Pricing derivatives, measuring risk, building models that ship"
CHART_SYMBOL = "SPY"
TAPE = ["SPY", "QQQ", "^VIX", "AAPL", "NVDA", "JPM", "GS", "TLT", "GLD", "EURUSD=X"]

W, H = 1200, 420            # canvas
CHART_TOP, CHART_BOT = 70, 300
VOL_TOP, VOL_BOT = 318, 372
N = 120                     # candles per screen (seamless loop = 2 copies)
SCROLL_SECONDS = 60
TAPE_SECONDS = 45

C = {
    "bg": "#0A1628", "grid": "#15263F", "up": "#2BC4A0", "down": "#F0566A",
    "amber": "#FFB000", "text": "#E8EEF5", "muted": "#7D8FA9",
}
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',monospace"
SERIF = "Georgia,'Times New Roman',serif"


# ---------------------------------------------------------------- data
def synthetic_ohlcv(n, seed=None):
    rng = random.Random(seed)
    mu, sigma, price = 0.0004, 0.014, 100.0
    rows = []
    for _ in range(n):
        o = price
        c = o * math.exp((mu - sigma**2 / 2) + sigma * rng.gauss(0, 1))
        hi = max(o, c) * (1 + abs(rng.gauss(0, sigma / 2)))
        lo = min(o, c) * (1 - abs(rng.gauss(0, sigma / 2)))
        v = abs(rng.gauss(1, 0.35)) * (1 + 4 * abs(c - o) / o / sigma)
        rows.append([o, hi, lo, c, v])
        price = c
    return rows


def real_ohlcv(symbol, n):
    import yfinance as yf
    df = yf.download(symbol, period="1y", interval="1d", progress=False, auto_adjust=True)
    df = df.tail(n)
    if len(df) < n:
        raise RuntimeError("not enough rows")
    cols = ["Open", "High", "Low", "Close", "Volume"]
    return [[float(df[c].iloc[i].squeeze()) for c in cols] for i in range(len(df))]


def real_tape(symbols):
    import yfinance as yf
    out = []
    for s in symbols:
        h = yf.Ticker(s).history(period="5d")["Close"].dropna()
        last, prev = float(h.iloc[-1]), float(h.iloc[-2])
        out.append((s, last, (last / prev - 1) * 100))
    return out


def synthetic_tape(symbols, seed=None):
    rng = random.Random(seed)
    base = {"SPY": 590, "QQQ": 510, "AAPL": 230, "MSFT": 440, "NVDA": 140,
            "JPM": 240, "GS": 580, "TLT": 92, "GLD": 245, "^VIX": 16, "EURUSD=X": 1.08}
    return [(s, base.get(s, 100) * (1 + rng.gauss(0, 0.03)), rng.gauss(0.1, 1.2)) for s in symbols]


def make_loopable(rows):
    """Remove linear drift so the last close meets the first open (seamless scroll)."""
    first, last = rows[0][0], rows[-1][3]
    n = len(rows)
    out = []
    for i, (o, hi, lo, c, v) in enumerate(rows):
        f_o = (first / last) ** (i / n)
        f_c = (first / last) ** ((i + 1) / n)
        f = (f_o + f_c) / 2
        out.append([o * f_o, hi * f, lo * f, c * f_c, v])
    # keep candles internally consistent after rescaling
    for r in out:
        r[1] = max(r[1], r[0], r[3])
        r[2] = min(r[2], r[0], r[3])
    return out


def stats(rows):
    rets = [math.log(r[3] / r[0]) for r in rows]
    m = sum(rets) / len(rets)
    sd = math.sqrt(sum((x - m) ** 2 for x in rets) / (len(rets) - 1))
    ann_mu, ann_sd = m * 252, sd * math.sqrt(252)
    peak, mdd = rows[0][0], 0.0
    for r in rows:
        peak = max(peak, r[3])
        mdd = min(mdd, r[3] / peak - 1)
    return ann_mu, ann_sd, (ann_mu / ann_sd if ann_sd else 0), mdd


# ---------------------------------------------------------------- svg
def fmt_price(p):
    return f"{p:,.0f}" if p >= 10000 else (f"{p:.4f}" if p < 5 else f"{p:,.2f}")


def build_chart(rows):
    lo = min(r[2] for r in rows)
    hi = max(r[1] for r in rows)
    pad = (hi - lo) * 0.08
    lo, hi = lo - pad, hi + pad
    vmax = max(r[4] for r in rows)
    y = lambda p: CHART_BOT - (p - lo) / (hi - lo) * (CHART_BOT - CHART_TOP)
    step = W / N
    body_w = step * 0.58

    parts = []
    for i, (o, h, l, c, v) in enumerate(rows):
        x = i * step + step / 2
        col = C["up"] if c >= o else C["down"]
        top, bot = y(max(o, c)), y(min(o, c))
        parts.append(
            f'<line x1="{x:.1f}" y1="{y(h):.1f}" x2="{x:.1f}" y2="{y(l):.1f}" stroke="{col}" stroke-width="1"/>'
            f'<rect x="{x - body_w / 2:.1f}" y="{top:.1f}" width="{body_w:.1f}" '
            f'height="{max(bot - top, 1):.1f}" fill="{col}"/>'
        )
        vh = v / vmax * (VOL_BOT - VOL_TOP)
        parts.append(
            f'<rect x="{x - body_w / 2:.1f}" y="{VOL_BOT - vh:.1f}" width="{body_w:.1f}" '
            f'height="{vh:.1f}" fill="{col}" opacity="0.35"/>'
        )

    # 20-period SMA, wrapping around so the line is continuous across the seam
    closes = [r[3] for r in rows]
    k = 20
    pts = []
    for i in range(N + 1):
        win = [closes[(i - j) % N] for j in range(k)]
        pts.append(f"{i * step + step / 2:.1f},{y(sum(win) / k):.1f}")
    sma = f'<polyline points="{" ".join(pts)}" fill="none" stroke="{C["amber"]}" stroke-width="1.6" opacity="0.9"/>'

    last_y = y(closes[-1])
    return "".join(parts) + sma, last_y, closes[-1]


LABELS = {"^VIX": "VIX", "EURUSD=X": "EUR/USD", "BTC-USD": "BTC"}


def build_tape(tape):
    items = []
    for s, p, ch in tape:
        s = LABELS.get(s, s)
        col = C["up"] if ch >= 0 else C["down"]
        arrow = "▲" if ch >= 0 else "▼"
        items.append(
            f'<tspan fill="{C["text"]}" font-weight="700">{s}</tspan>'
            f'<tspan fill="{C["muted"]}"> {fmt_price(p)} </tspan>'
            f'<tspan fill="{col}">{arrow} {abs(ch):.2f}%</tspan>'
            f'<tspan fill="{C["grid"]}">      ┃      </tspan>'
        )
    return "".join(items)


def render(raw, tape, source):
    rows = make_loopable(raw)
    chart, last_y, _ = build_chart(rows)
    last_close = raw[-1][3]
    tape_inner = build_tape(tape)
    mu, sd, sharpe, mdd = stats(raw)  # stats from the untouched series
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    tape_w = 1600

    grid = "".join(
        f'<line x1="0" y1="{yy}" x2="{W}" y2="{yy}" stroke="{C["grid"]}" stroke-width="1"/>'
        for yy in range(CHART_TOP, CHART_BOT + 1, 46)
    ) + "".join(
        f'<line x1="{xx}" y1="{CHART_TOP}" x2="{xx}" y2="{VOL_BOT}" stroke="{C["grid"]}" stroke-width="1" stroke-dasharray="2 6"/>'
        for xx in range(0, W + 1, 100)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{NAME}: {TAGLINE}">
<title>{NAME}</title>
<style>
  .scroll {{ animation: scroll {SCROLL_SECONDS}s linear infinite; }}
  .tape   {{ animation: tape {TAPE_SECONDS}s linear infinite; }}
  .pulse  {{ animation: pulse 1.6s ease-in-out infinite; }}
  .rise   {{ animation: rise 1.2s ease-out both; }}
  .rise2  {{ animation: rise 1.2s ease-out .5s both; }}
  .blink  {{ animation: blink 1s steps(1) infinite; }}
  @keyframes scroll {{ from {{ transform: translateX(0) }} to {{ transform: translateX(-{W}px) }} }}
  @keyframes tape   {{ from {{ transform: translateX(0) }} to {{ transform: translateX(-{tape_w}px) }} }}
  @keyframes pulse  {{ 0%,100% {{ opacity: 1; r: 4px }} 50% {{ opacity: .35; r: 7px }} }}
  @keyframes rise   {{ from {{ opacity: 0; transform: translateY(14px) }} to {{ opacity: 1; transform: translateY(0) }} }}
  @keyframes blink  {{ 50% {{ opacity: 0 }} }}
  @media (prefers-reduced-motion: reduce) {{ .scroll,.tape,.pulse,.blink {{ animation: none }} }}
</style>
<defs>
  <radialGradient id="veil" cx="50%" cy="48%" r="55%">
    <stop offset="0%" stop-color="{C["bg"]}" stop-opacity="0.92"/>
    <stop offset="55%" stop-color="{C["bg"]}" stop-opacity="0.55"/>
    <stop offset="100%" stop-color="{C["bg"]}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="edges" x1="0" x2="1">
    <stop offset="0" stop-color="{C["bg"]}"/><stop offset=".08" stop-color="{C["bg"]}" stop-opacity="0"/>
    <stop offset=".92" stop-color="{C["bg"]}" stop-opacity="0"/><stop offset="1" stop-color="{C["bg"]}"/>
  </linearGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="10"/></clipPath>
</defs>

<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="{C["bg"]}"/>
  {grid}

  <!-- chart: two identical copies scroll left for a seamless loop -->
  <g class="scroll">
    <g>{chart}</g>
    <g transform="translate({W},0)">{chart}</g>
  </g>

  <!-- last price marker -->
  <line x1="0" y1="{last_y:.1f}" x2="{W}" y2="{last_y:.1f}" stroke="{C["amber"]}" stroke-width="1" stroke-dasharray="4 4" opacity=".55"/>
  <rect x="{W - 96}" y="{last_y - 11:.1f}" width="84" height="22" rx="3" fill="{C["amber"]}"/>
  <text x="{W - 54}" y="{last_y + 4.5:.1f}" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="{C["bg"]}">{fmt_price(last_close)}</text>
  <circle class="pulse" cx="{W - 108}" cy="{last_y:.1f}" r="4" fill="{C["amber"]}"/>

  <rect width="{W}" height="{H}" fill="url(#edges)"/>
  <rect width="{W}" height="{H}" fill="url(#veil)"/>

  <!-- ticker tape -->
  <rect width="{W}" height="36" fill="#071020"/>
  <line x1="0" y1="36" x2="{W}" y2="36" stroke="{C["grid"]}"/>
  <g class="tape" font-family="{MONO}" font-size="13">
    <text x="0" y="23" textLength="{tape_w}" lengthAdjust="spacing">{tape_inner}</text>
    <text x="{tape_w}" y="23" textLength="{tape_w}" lengthAdjust="spacing">{tape_inner}</text>
  </g>

  <!-- name -->
  <g class="rise">
    <text x="{W / 2}" y="196" text-anchor="middle" font-family="{SERIF}" font-size="58" fill="{C["text"]}" letter-spacing="0.5">{NAME}</text>
  </g>
  <g class="rise2">
    <text x="{W / 2}" y="236" text-anchor="middle" font-family="{MONO}" font-size="17" fill="{C["amber"]}">{TAGLINE}<tspan class="blink">▍</tspan></text>
  </g>

  <!-- footer stats -->
  <rect y="{H - 34}" width="{W}" height="34" fill="#071020"/>
  <line x1="0" y1="{H - 34}" x2="{W}" y2="{H - 34}" stroke="{C["grid"]}"/>
  <text x="20" y="{H - 12}" font-family="{MONO}" font-size="12" fill="{C["muted"]}">{source} <tspan fill="{C["text"]}">{CHART_SYMBOL} 1D</tspan>   μ <tspan fill="{C["text"]}">{mu:+.1%}</tspan>   σ <tspan fill="{C["text"]}">{sd:.1%}</tspan>   Sharpe <tspan fill="{C["text"]}">{sharpe:.2f}</tspan>   MaxDD <tspan fill="{C["down"]}">{mdd:.1%}</tspan>   <tspan fill="{C["amber"]}">━</tspan> SMA20</text>
  <text x="{W - 20}" y="{H - 12}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{C["muted"]}">updated {stamp}</text>
</g>
</svg>
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--synthetic", action="store_true", help="skip network, use simulated data")
    ap.add_argument("--out", default="assets/market-header.svg")
    args = ap.parse_args()

    source = "SIM"
    if not args.synthetic:
        try:
            rows, tape, source = real_ohlcv(CHART_SYMBOL, N), real_tape(TAPE), "LIVE"
        except Exception as e:  # network down, yfinance missing, rate-limited...
            print(f"real data unavailable ({e}); using synthetic data")
    if source == "SIM":
        rows, tape = synthetic_ohlcv(N), synthetic_tape(TAPE)

    svg = render(rows, tape, source)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg, encoding="utf-8")
    print(f"wrote {out} ({source}, {len(svg) / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
