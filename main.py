from pathlib import Path

ENTRY = (
    "00:05 UTC daily: 1) Helius RPC: TPS, failed tx, priority fees; "
    "Birdeye/Jupiter: SOL price/liquidity/volume; Pyth: confidence; "
    "Dune: whale/DEX flows; LunarCrush: sentiment. 2) Python/pandas z-scores "
    "vs 30d same-hour median; flag |z|>=3, SOL 1h>=3%, liquidity -20%/24h, "
    "failed tx>10%, fee p90 2x, whale flow>$5m, Pyth conf.>1%. 3) Need 2 "
    "independent signals; LLM drafts cited brief, no trade call. 4) PagerDuty "
    "urgent, Slack digest; dedupe signal+asset, 6h cooldown, re-alert only if "
    "severity rises. 5) Cache, backoff+jitter; label stale>10m; missing "
    "feed=partial report+ops alert; cap API/LLM spend."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
