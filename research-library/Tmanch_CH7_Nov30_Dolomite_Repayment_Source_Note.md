# November 30, 2026 — Dolomite USD1 repayment and withdrawal sequence

**Ledger:** J20-2026-164; follows [J20-2026-161](Tmanch_CH7_Nov28_WLFI_Dolomite_Source_Note.md). Fresh USD1 moved on Ethereum, distinct from the weekend's reported internal offsets and from USD1 issuer redemptions.

All three Ethereum receipts have success status. Amounts below use USD1 token transfer logs, not Dolomite event amounts added a second time.

| UTC | Block | USD1 net transfer | Transaction |
|---|---:|---:|---|
| 18:07:23 | 26529784 | 13,948,356.780264 into Margin | [Receipt](https://etherscan.io/tx/0xcbe4e266008817bd70f8a71e432795f9c1cd2731b5fbcdaeea041946e654bee0) |
| 18:07:35 | 26529785 | 1,579,303.005142367343117471 out | [Receipt](https://etherscan.io/tx/0xf0805beeee76fba397ff548423c97e80fe96cff9c5c86e020d85b2f8e0e180ea) |
| 18:07:47 | 26529786 | 12,369,440.245229207016195576 out | [Receipt](https://etherscan.io/tx/0xbc86a23323933eb70425780f358d2a5dc5f61a05757409e034c17b2cec6150ab) |

USD1 contract `0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d`; Margin `0x003ca23fd5f0ca87d01f6ec6cd14a8ae60c2b97d`. The inflow receipt has one USD1 Transfer to Margin; separate Approval logs and protocol events are not transfers. The funded USD1 came via `0xf8b2c637a68cf6a17b1df9f8992eebeff63d2dff`, not directly from the externally owned transaction sender; [Bitquery’s contract/account analysis, §7](https://bitquery.io/investigations/usd1-dolomite-pool-stuck-lenders#:~:text=Repaid%2C%2018%3A07%20UTC) attributes the account repayment to World Liberty and computes $17.3 million USD1 remaining debt across two Safes. Beneficial ownership of the outgoing coins is not shown by the receipts; Bitquery labels the larger recipient Gate-linked and the smaller recipient a Binance deposit address. No Gate compensation established.

**Archived balance check.** USD1 `balanceOf(Margin)` at block 26529783 was 386.470107574359313047. Adding the inflow and subtracting the two withdrawals gives exactly zero, the independently read balance at block 26529786 and at block [26529827](https://etherscan.io/block/26529827) (18:15:59 UTC). At block 26529827, read Dolomite market 1 supply `getMarketTotalPar` (`0xcb04a34c`, second word `0x485c494d29f703f99808c1`) and supply index `getMarketCurrentIndex` (`0x56ea84b2`, second word `0xe83278c9ea08ec5`). Multiply raw integers and divide by 10^36 for approximately **91,478,248.98 USD1 in lender balances**. This snapshot is liquidity, not a measure of reserve shortfall or realized loss.

**Implication:** Two withdrawing accounts obtained all available cash within two blocks of the new inflow, including the small preexisting balance. Other suppliers remained exposed to lack of immediately withdrawable liquidity. No proven payout to a family member or national-policy effect.
