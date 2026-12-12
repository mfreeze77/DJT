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

## December 1 collateral return and evening USD1 balance

The [successful transaction](https://etherscan.io/tx/0xd0a3c50bfdc73b4c5a1f6d60764879e60d70b37c4d080054bbce481bd3c5c159) at block **26535857**, **14:27:47 UTC**, contains one WLFI token transfer from Margin to the World Liberty multisig `0x5be9a4959308a0d0c7bc0870e319314d8d957dbb`, for exactly **4,990,000,000 WLFI**. ERC-20 contract `0xda5e1988097297dcdc1f90d4dfe7909e847cbef6`; Transfer data `0x101fa19a08fe7fe83e000000` (18 decimals). Receipt offsets 7/9 contain Dolomite market-1 internal transfer and market-13 withdrawal events for the same numbered receiving account, `0x4747…4747`; the indexed ownership addresses differ on the two sides of the internal transfer. The raw USD1 delta magnitude in word 5 of the transfer event is `0x6c96916ea5589a132ea18`, or 8,204,689.140098576227166744. This is an internal credit, not added to gross external USD1 funding. No USD1 contract logs were emitted in the receipt. Independently read USD1 `balanceOf(Margin)` was exactly zero at blocks 26535856 and 26535857. [World Liberty's statement](https://x.com/worldlibertyfi/status/2127788658308546775) says its separate remaining position had approximately 7.43 million USD1 debt against 9.02 million USDC collateral; these are company-reported figures and not the internal transfer's amount or all USD1-market lending.

From the morning snapshot to [block 26538525, 23:23:35 UTC](https://etherscan.io/block/26538525), four actual inflows and four outflows totaled exactly **4,530,348.178496051670360224 USD1 on each side**. This is additional to the earlier verified seven major inflows and is not assigned in full to World Liberty; the 21:03 deposit came from a different address.

| Time UTC | Block | USD1 | Direction | Transaction |
|---|---:|---:|---|---|
| 14:08:23 | 26535760 | 1753368.088741814523600131 | In | [Transfer](https://etherscan.io/tx/0x2bd784e81e8fb2b11f24af9acee025bb06c26ae42272dbbe5aa6dbb176269b06) |
| 14:08:47 | 26535762 | 1753368.088741814523600131 | Out | [Transfer](https://etherscan.io/tx/0x7b81f642afa2c40ea324d1565ed26dac5e2e508145c7cda7edc4890a70bed047) |
| 14:20:11 | 26535819 | 770758.647060182009500182 | In | [Transfer](https://etherscan.io/tx/0xf2365ebd222e9a879882407ecf6528e70e899a70a7875d165ac2883d128f1d48) |
| 14:20:23 | 26535820 | 770758.647060182009500182 | Out | [Transfer](https://etherscan.io/tx/0xf76736fc866b841d367b0e5dee5c45712934e144105b7fa7863edbd7c2eb3630) |
| 18:04:11 | 26536936 | 10000 | In | [Transfer](https://etherscan.io/tx/0x4832f938431b3ffbcc066095a0adedf596c178731d0933e596c3be54c6d9d958) |
| 18:05:11 | 26536941 | 10000 | Out | [Transfer](https://etherscan.io/tx/0xdd55e2d95a8f38efd65f6c7b8f025617c6bc298513f98dddd6d55051cb9c8331) |
| 21:03:23 | 26537827 | 1996221.442694055137259911 | In | [Transfer](https://etherscan.io/tx/0x618ca05a93a56b8f706dd2131132ef0d655dcae1830637d5540d8514c5b3c2f5) |
| 21:03:35 | 26537828 | 1996221.442694055137259911 | Out | [Transfer](https://etherscan.io/tx/0x978307fd0c1c0b45e3e464b7dd8fb4666812cc88955dafda71ac0f93638cac53) |

At the 23:23:35 snapshot, independently read Margin cash was **zero USD1**, and market-1 supply was **79,645,502.33 USD1** (raw second words `0x3ef34cf36f046c0385a0d3` and `0xe861ea3b5461b86` using the method above). The borrower recovered its posted token collateral after the account-level change; residual suppliers were still illiquid at the snapshot. No family distribution, realized lender loss, or BitGo reserve shortfall shown.

## AI Financial amendment and related exposure

The [December 1 Form 10-Q/A, introductory statement](https://www.sec.gov/Archives/edgar/data/862861/000149315226054713/form10-qa.htm#:~:text=uses%20the%20Dolomite.io) replaces the second paragraph of Note 21. AI Financial explicitly says Concrete uses Dolomite to facilitate the Note 8 arrangement. It cites World Liberty's chief technology officer as a Dolomite co-founder and World Liberty's chief executive as AI Financial board chair. The company says Dolomite is not a related party to AI Financial and that it is unaware of common ownership between Concrete and Dolomite. The replacement removes the original paragraph's statement attributing ownership of Concrete to World Liberty's CTO; do not carry it forward as fact.

[Original Note 8](https://www.sec.gov/Archives/edgar/data/862861/000149315226051057/R14.htm) separately records a 3 million USDC advance on August 3, 2026; $114.5 million fair value of pledged WLFI in the Concrete wallets at September 26, 2026; and contractually defined loss exposure on Concrete's Prime portfolio, valued at about $28.2 million at quarter end. No qualified loss was reported through October 13, 2026. These are an advance, collateral value and portfolio basis for contingent exposure, not additive debt or realized losses. The separate November 5 343.4 million WLFI margin-call transfer is not re-counted. The amendment establishes venue, not control or a particular currently outstanding on-chain balance.

[FDIC Chair Travis Hill's written testimony, pp. 9–10](https://financialservices.house.gov/uploadedfiles/hhrg-119-ba00-wstate-hillt-20261201.pdf#page=9) raises the mechanics and funding for resolution of failed uninsured national-bank stablecoin issuers under GENIUS Act §11(g), and argues against tapping the Deposit Insurance Fund. It is policy context, not a new rule or an intervention in USD1, and does not make Dolomite loans insured. [World Liberty Trust's OCC approval](https://www.occ.gov/topics/charters-and-licensing/interpretations-and-decisions/2026/cd1385.pdf#page=1) is preliminary and conditional.

## December 1 OCC hearing follow-up

The [House committee record](https://financialservices.house.gov/calendar/eventsingle.aspx?EventID=411254) verifies Comptroller Jonathan Gould's appearance at its December 1 prudential regulators hearing. [The Block's account of his exchange with Rep. Sam Liccardo](https://www.theblock.co/news/regulation/2026-12-02-us-occ-world-liberty-usd1-stablecoin-depegging-dolomite-448986) reports Gould said the OCC plans to look into USD1's loss of its peg and supervises its separate issuer. The live exchange is not part of the [OCC's written testimony summary](https://occ.gov/news-issuances/news-releases/2026/nr-occ-2026-107.html); treat the remarks as attributed and not as a published formal case opening or a finding. The [OCC’s August conditional charter decision](https://www.occ.gov/topics/charters-and-licensing/interpretations-and-decisions/2026/cd1385.pdf#page=1) separately identifies BitGo as the then issuer and custodian. No sanction, reserve shortfall, bailout or approval to transfer USD1 issuance is established. Keep market-price behaviour, supervised issuer redemption and Dolomite lending liquidity separate.

For the subsequent signed December 4 congressional request to OCC and CFTC, see [J20-2026-178](Tmanch_CH7_Dec04_World_Liberty_Oversight_Source_Note.md). It is not a regulator finding or new on-chain liquidity evidence.
