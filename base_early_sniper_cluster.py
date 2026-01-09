import requests, time
from collections import defaultdict

def early_sniper_cluster():
    print("Base — Early Sniper Cluster (10+ buys from similar wallets in <60 sec)")
    cluster = defaultdict(int)

    while True:
        try:
            r = requests.get("https://api.dexscreener.com/latest/dex/transactions/base?limit=500")
            now = time.time()

            for tx in r.json().get("transactions", []):
                if tx.get("side") != "buy" or tx.get("valueUSD", 0) < 5000:
                    continue

                age = now - tx.get("timestamp", 0)
                if age > 60: continue

                wallet = tx["from"][:12]  # first 12 chars as pattern
                pair = tx["pairAddress"]

                key = (pair, wallet)
                cluster[key] += 1

                if cluster[key] >= 10:
                    token = tx["token0"]["symbol"] if "WETH" in tx["token1"]["symbol"] else tx["token1"]["symbol"]
                    print(f"EARLY SNIPER CLUSTER\n"
                          f"{token} — 10+ buys from pattern {wallet}...\n"
                          f"Total USD: ${tx['valueUSD']*cluster[key]:,.0f}+\n"
                          f"https://dexscreener.com/base/{pair}\n"
                          f"→ Coordinated sniper group active\n"
                          f"{'CLUSTER'*25}")
                    del cluster[key]

        except:
            pass
        time.sleep(1.3)

if __name__ == "__main__":
    early_sniper_cluster()
