# November 30, 2026 — Dolomite USD1 repayment and withdrawal sequence

**Ledger:** J20-2026-164; follows [J20-2026-161](Tmanch_CH7_Nov28_WLFI_Dolomite_Source_Note.md). Fresh USD1 moved on Ethereum, distinct from the weekend's reported internal offsets and from USD1 issuer redemptions.

All three Ethereum receipts have success status. Amounts below use USD1 token transfer logs, not Dolomite event amounts added a second time.

| UTC | Block | USD1 net transfer | Transaction |
|---|---:|---:|---|
| 18:07:23 | 26529784 | 13,948,356.780264 into Margin | [Receipt](https://etherscan.io/tx/0xcbe4e266008817bd70f8a71e432795f9c1cd2731b5fbcdaeea041946e654bee0) |
| 18:07:35 | 26529785 | 1,579,303.005142367343117471 out | [Receipt](https://etherscan.io/tx/0xf0805beeee76fba397ff548423c97e80fe96cff9c5c86e020d85b2f8e0e180ea) |
| 18:07:47 | 26529786 | 12,369,440.245229207016195576 out | [Receipt](https://etherscan.io/tx/0xbc86a23323933eb70425780f358d2a5dc5f61a05757409e034c17b2cec6150ab) |

USD1 contract `0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d`; Margin `0x003ca23fd5f0ca87d01f6ec6cd14a8ae60c2b97d`. The inflow receipt has one USD1 Transfer to Margin; separate Approval logs and protocol events are not transfers. The funded USD1 came via `0xf8b2c637a68cf6a17b1df9f8992eebeff63d2dff`, not directly from the externally owned transaction sender; [Bitquery’s contract/account analysis, §7](https://bitquery.io/investigations/usd1-dolomite-pool-stuck-lenders#:~:text=First%20payment%2C%2018%3A07%20UTC) attributes the account repayment to World Liberty and computed approximately 17.3 million USD1 remaining debt across two Safes after the first payment, before later payments. Beneficial ownership of the outgoing coins is not shown by the receipts; Bitquery labels the larger recipient Gate-linked and the smaller recipient a Binance deposit address. No Gate compensation established.

**Archived balance check.** USD1 `balanceOf(Margin)` at block 26529783 was 386.470107574359313047. Adding the inflow and subtracting the two withdrawals gives exactly zero, the independently read balance at block 26529786 and at block [26529827](https://etherscan.io/block/26529827) (18:15:59 UTC). At block 26529827, read Dolomite market 1 supply `getMarketTotalPar` (`0xcb04a34c`, second word `0x485c494d29f703f99808c1`) and supply index `getMarketCurrentIndex` (`0x56ea84b2`, second word `0xe83278c9ea08ec5`). Multiply raw integers and divide by 10^36 for approximately **91,478,248.98 USD1 in lender balances**. This snapshot is liquidity, not a measure of reserve shortfall or realized loss.

**Implication:** Two withdrawing accounts obtained all available cash within two blocks of the new inflow, including the small preexisting balance. Other suppliers remained exposed to lack of immediately withdrawable liquidity. No proven payout to a family member or national-policy effect.

## December 1 verification: repeated inflows, no durable recovery

Ethereum USD1 Transfer logs filtered by Margin recipient show seven material router-to-Margin inflows totaling **21,327,586.200978391912220008 USD1**, including the first 13.95 million already recorded above. The next six contributed 7,379,229.420714391912220008 USD1. Smaller transfers outside this table are excluded from that subtotal but included when reconciling cash.

| UTC | Block | USD1 into Margin | ERC-20 logs |
|---|---:|---:|---|
| 2026-11-30 18:07:23 | 26529784 | 13948356.780264 | [Transfer](https://etherscan.io/tx/0xcbe4e266008817bd70f8a71e432795f9c1cd2731b5fbcdaeea041946e654bee0) |
| 2026-11-30 18:20:35 | 26529850 | 4410000 | [Transfer](https://etherscan.io/tx/0xe1b9f14e70b2ba7e331ee34520665f0b4b852a333c971088fb1ecf132a0cb82e) |
| 2026-11-30 23:04:35 | 26531264 | 1268925.183456337915021853 | [Transfer](https://etherscan.io/tx/0xdf006cfd1a5e3a24e97f48a7f3eef150c737fd1ff681e43014e9f502d0948c23) |
| 2026-12-01 00:16:59 | 26531626 | 1304984.237258053997198155 | [Transfer](https://etherscan.io/tx/0xe949a49cde4428076042677c4f488b1395abf3c1d5db5be2d50b7e29e27e2228) |
| 2026-12-01 01:38:35 | 26532031 | 180133 | [Transfer](https://etherscan.io/tx/0xb573430f7bdd06d0bb6df27b31cc8687fca7716af6de8e5d8badfb80f99d74a9) |
| 2026-12-01 02:27:59 | 26532276 | 98080 | [Transfer](https://etherscan.io/tx/0xc18a15f5ee849c046484d7cd9ae48198536b8606bf2668d56f5a810dac6ccf0f) |
| 2026-12-01 02:47:35 | 26532373 | 117107 | [Transfer](https://etherscan.io/tx/0xd1e4924930daa2977bd623629ffae85a999410a365726833d1820ad78dfec23d) |

- Across blocks 26529784–26532410, all token inflows totaled 21,327,636.748883093374192558 USD1; outflows totaled 21,327,802.216011143246491976 USD1. Adding opening cash of 386.470107574359313047 USD1 gives 221.002979524487013629 USD1, equal to the historical balance at [block 26532410, 02:54:59 UTC](https://etherscan.io/block/26532410). The same market-1 supply method gives 84,211,890.49 USD1 in lender balances.
- The recipient ending `85cf` received **18,663,399.205648892203963933 USD1** in that window (roughly 87.5% of token outflows). [Bitquery, §§ 4 and 7](https://bitquery.io/investigations/usd1-dolomite-pool-stuck-lenders) labels the recipient Gate-linked and attributes the seven repayments to World Liberty accounts, with about 10 million USD1 still owed by the borrowing Safe early December 1. Receipts establish the address and movements, not who beneficially owns the tokens or whether exchange users were compensated.
- From that early snapshot to [block 26535718, 13:59:59 UTC](https://etherscan.io/block/26535718), 73.514030519878262491 USD1 flowed in and 294.517010044365276120 USD1 flowed out, bringing Margin cash to **exactly zero** again. Supply raw second words were `0x428617fc27bd9f2adeb79d` and `0xe8529c8505fa9b1`; lender balances were approximately **84,144,967.57 USD1**. These are lender balances at this protocol, not BitGo reserve liabilities, and are snapshots, not cumulative realized losses.

**Delta:** The first two withdrawals were the beginning of a pattern across several payments. More debt was reduced and a small number of withdrawing addresses recovered most of the newly available tokens, while the residual suppliers still had no liquid USD1 at the later check. No U.S./allied or Russian national effect established.
