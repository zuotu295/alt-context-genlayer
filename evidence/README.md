# Stable Studionet evidence

Chain **61999** · [Contract](https://explorer-studio.genlayer.com/address/0xEdC74Fb2DB3e7f101A9ca3498816BEAbdDF9ec02) · [Readbacks and receipts](studionet-v2.json)

Source SHA-256: `e5b7f22f39185648e36af072fc7106d40a9e5d7b5add8213f97d65ad3fddedf6`.

The [official GenVM lint and SDK validation](genvm-lint.txt) used the source identified by this digest. The read-only verifier independently compares its bytes against the deployed contract through the official RPC.

| Step | Finalized execution | Evidence |
| --- | --- | --- |
| deployment | SUCCESS | [Transaction](https://explorer-studio.genlayer.com/tx/0x7f9a5934db1b06db2022a78fd332e56583744bdaf4bb6a20b8ec09edc80ce6f0) |
| define | SUCCESS | [Transaction](https://explorer-studio.genlayer.com/tx/0xcd08255f7042681ca93cbc529d5e9928d35b73968ae48a0204c3e1fe63433a34) |
| propose-1 | SUCCESS | [Transaction](https://explorer-studio.genlayer.com/tx/0x0460b38ba28a1f7e7443cf9623ba540cab11d7e48a243e546742aa47cbfc8f9c) |
| assess-1 | SUCCESS | [Transaction](https://explorer-studio.genlayer.com/tx/0xbb57ebd4c1788397488456b47daab38b44fd415413d1a6ebfc8c3c4b06c9193b) |
| wrong-publisher | ERROR · PUBLISHER_REQUIRED | [Transaction](https://explorer-studio.genlayer.com/tx/0x3f3609c6e43001a6cda86b99d0293c436a52efe9cb9f72dc8ac2a0a7d8e7fc35) |
| publish | SUCCESS | [Transaction](https://explorer-studio.genlayer.com/tx/0xf6579eab2b9e7d07356b56c140a87a01f27e296802b63a229c17da9f842ab0ee) |
| repeat-publish | ERROR · REVISION_NOT_CLEARED | [Transaction](https://explorer-studio.genlayer.com/tx/0x885c2663cd09b2b36600e31f59d1f864112c4e7dbbbd76da9f4c7b7d2a5b3f5d) |
| propose-2 | SUCCESS | [Transaction](https://explorer-studio.genlayer.com/tx/0x42dc3166777e4a19a5b53610a781f2f8217ef355df3ff5a132def231797d96b0) |
| assess-2 | SUCCESS | [Transaction](https://explorer-studio.genlayer.com/tx/0x20f67bc4b642984e453b420359204e70dd12b43e83adee3096d2868ce572010c) |
| blocked-publish | ERROR · REVISION_NOT_CLEARED | [Transaction](https://explorer-studio.genlayer.com/tx/0x884a9291c1de5af9cf890759fbc6b0afde23054a8a791d6c69b25ec6a97a2de7) |

Expected rejects were verified with a real finalized error receipt and an unchanged finalized state readback.

The first deployment failed during constructor address assignment. Its [historical record](initial-deployment.json) preserves the failure separately. The table above describes the corrected deployment.
