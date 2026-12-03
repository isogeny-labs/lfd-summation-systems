# Preserved preview artifacts

These directories preserve exact bytes from the three already recorded preliminary preview attempts. They do not report a new build or canonical publication qualification. Original receipts retain their original transient paths; each archive manifest maps those paths to repository-relative copies and verifies the same hashes.

| Attempt | Archive | Source SHA256 | PDF SHA256 |
|---|---|---|---|
| 1 | `attempt-1-archive/` | `cbde47db6a20c986fa1534116a57f4d3288eb940a1420ee3e600c70c165ee2b2` | `14f13791d62167e2387429045fa2c6840d2cfef436cfe3c716370d6f8f809a6b` |
| 2 | `attempt-2-archive/` | `e05a0e7a16ba79ad58348be586e4a5cd5f243245ae00e92ef3d18f82c2dfe345` | `1013b3df451182bf22cbeb47370b9eaddffb06aa6aa7bf5d012fc7de5096e0c8` |
| 3 | `attempt-3-archive/` | `7d7ae4632a4ca575289391d8963db7caabc9caa529fc8f952351ef40d0f58f3e` | `6720f21b4fd739dda904457d8bc7aebf843f46ae48d04e5ceca99f58cfddc3ad` |

Each archive contains the candidate source snapshot, all three raw stdout/stderr/TeX logs, final TeX metadata (log/AUX/FLS/pdfinfo), and the exact preview PDF. The PDFs are retained because the existing receipts bind their exact byte hashes; no rendered PNGs were added. The manifests bind every retained file to its original locator and digest. The current six reviewed manuscript/status files, canonical PDF, generated TeX data and canonical verification reports were verified unchanged.
