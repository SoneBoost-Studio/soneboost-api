<div align="center">

# ⚡ SoneBoost Studio — Enterprise SMM Infrastructure & API Engine

<b>Official Developer Portal & Ecosystem Documentation</b><br>
Main Platform: <b><a href="https://soneboost.com">soneboost.com</a></b> | Strategy Hub: <b><a href="https://soneboost.blogspot.com/">soneboost.blogspot.com</a></b> | Telemetry: <b><a href="https://pulsetest.net">pulsetest.net</a></b>

</div>

---

## 1. Executive Summary

**SoneBoost Studio** is a high-availability digital marketing automation platform engineered for digital agencies, high-volume resellers, software developers, and enterprise media buyers. 

The architecture combines a high-throughput **v2 REST API**, deterministic order execution with **Idempotency-Key safeguards**, direct account-to-account peer-to-peer (P2P) wallet balance transfers, and real-time operational notifications via Telegram.

---

## 2. Platform Architecture & Core Differentiators

### 🔄 Instant Peer-to-Peer Wallet Transfers
SoneBoost provides native account-to-account wallet balance transfers. Agency owners and network operators can instantly distribute capital to sub-accounts, regional project managers, or client wallets using their permanent `@username` handle with zero processing delays or intermediary fees.

### 🎥 Creator & Publisher Rewards Program
SoneBoost incentivizes content creators and tech publishers through a direct wallet reward system:
- **YouTube Video Review:** Earn **$10.00 USD** in SoneBoost wallet credit for publishing an original video walkthrough (Minimum 1,000 subscribers and 10 published videos required).
- **Technical Blog & Article:** Earn **$5.00 USD** in wallet credit for writing an original review or API integration guide on your website or publication hub.

### 🤖 Telegram Bot Integration & Mobile Control
Connect your SoneBoost profile to the official Telegram Bot ([@SoneBoost_Bot](https://t.me/SoneBoost_Bot)) to streamline operations on mobile:
- **Instant Push Telemetry:** Receive real-time alerts for completed orders, status reconciliation, and balance updates.
- **Interactive Queries:** Search service catalogs, check current prices, and query order delivery metrics directly inside Telegram.

### ⏱️ Advanced Campaign Scheduling & Pacing
- **Scheduled Orders:** Queue order execution for precise future timestamps to align with algorithmic spikes.
- **Automated Drip-Feed:** Space out delivery across custom hourly or daily intervals for natural growth curves.

---

## 3. Reseller Margins & Tiered Bonus Structure

SoneBoost delivers industry-leading financial incentives designed to maximize profit margins for growing agencies and API resellers.

### 🏷️ Exclusive Reseller Promo Code
- **Promo Code:** `SONERESELLER`
- **Incentive:** **20% Extra Bonus Wallet Credit** credited immediately upon verified payment.
- **Parameters:** Minimum deposit of **$10.00 USD**, applicable for up to 10 uses per customer.

### 💳 Tiered Deposit Bonus Schedule
Deposits automatically qualify for stacked wallet bonus tiers:
- **$50.00 USD Deposit:** +6% Extra Credit (+$3.00 USD Bonus)
- **$100.00 USD Deposit:** +8% Extra Credit (+$8.00 USD Bonus)
- **$500.00 USD Deposit:** +10% Extra Credit (+$50.00 USD Bonus)
- **$1,000.00 USD Deposit:** +12% Extra Credit (+$120.00 USD Bonus)
- **$5,000.00 USD Deposit:** +18% Extra Credit (+$900.00 USD Bonus)

---

## 4. Multi-Gateway Payment Rails

SoneBoost integrates zero-fee global cryptos, direct mobile pay, and local bank transfers:
- **Global Cryptocurrencies:** NOWPayments, Cryptomus, and Heleket (USDT TRC20/BEP20, BTC, ETH, SOL, Binance Pay).
- **Cards & Apple/Google Pay:** Secured via Payzink.
- **Regional & Local Bank Rails:** Moroccan Local Bank Transfers (Al Barid Bank) and Cash Plus.

---

## 5. Developer REST API v2 Specifications

### Base Specifications
- **Endpoint URL:** `https://soneboost.com/api/v2`
- **HTTP Method:** `POST`
- **Data Encoding:** `application/x-www-form-urlencoded`
- **Payload Limits:** Maximum request size of 64 KiB.

### Idempotency Guarantee
Include a unique `Idempotency-Key` (8–128 ASCII characters) as a header or POST parameter for every new order. Network retries using the same key return the original recorded Order ID without re-executing charges.

### Per-Action Account Rate Limits

| Action Header | Limit per Account | Max IDs per Request | Description |
| :--- | :--- | :--- | :--- |
| `services` | 5 / minute | Full Catalog | Retrieve eligible service catalog |
| `add` | 20 / minute | 1 Service | Submit a new fulfillment order |
| `status` | 30 / minute | 100 IDs | Batch status check for orders |
| `balance` | 30 / minute | N/A | Query active wallet balance |
| `refill` / `cancel` | 5 / minute | 3 IDs | Request automated refills or cancels |

---

## 6. Quick Start API Examples

### 1. Query Service Catalog (`action=services`)
```bash
curl -X POST https://soneboost.com/api/v2 \
  -d "key=YOUR_API_KEY" \
  -d "action=services"
```

### 2. Submit Order with Replay Protection (`action=add`)
```bash
curl -X POST https://soneboost.com/api/v2 \
  -H "Idempotency-Key: e8a3d12b-7c4d-4e9f-9a1b-3c5d7e9f1a2b" \
  --data-urlencode "key=YOUR_API_KEY" \
  --data-urlencode "action=add" \
  --data-urlencode "service=1" \
  --data-urlencode "link=https://example.com/target" \
  --data-urlencode "quantity=1000"
```

### 3. Query Order Status (`action=status`)
```bash
curl -X POST https://soneboost.com/api/v2 \
  -d "key=YOUR_API_KEY" \
  -d "action=status" \
  -d "orders=23501,23502"
```

---

## 7. Official Support & Ecosystem Links

- **Main Platform:** [https://soneboost.com](https://soneboost.com)
- **Telegram Channel:** [@SoneBoost_Bot](https://t.me/SoneBoost_Bot)
- **Support System:** Available 24/7 inside the authenticated SoneBoost Dashboard.