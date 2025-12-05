from web3 import Web3
import sqlite3
import time

RPC = "wss://base-mainnet.g.alchemy.com/v2/demo"
w3 = Web3(Web3.WebsocketProvider(RPC))

conn = sqlite3.connect("mempool.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS txs (
    hash TEXT PRIMARY KEY,
    sender TEXT,
    to_addr TEXT,
    value REAL,
    gas_price REAL,
    input_size INTEGER,
    timestamp INTEGER
)
""")

pending_filter = w3.eth.filter("pending")

while True:
    try:
        new = pending_filter.get_new_entries()
        for h in new:
            try:
                tx = w3.eth.get_transaction(h)
                cur.execute("""
                    INSERT OR IGNORE INTO txs VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    tx.hash.hex(),
                    tx["from"],
                    tx.to if tx.to else "",
                    tx.value,
                    tx.gasPrice,
                    0 if tx.input == "0x" else len(tx.input),
                    int(time.time())
                ))
                conn.commit()
            except:
                pass
    except:
        time.sleep(1)
