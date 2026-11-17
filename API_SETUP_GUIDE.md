# ⚡ SoneBoost API Key Setup & Integration Guide (v2 REST API)

This guide walks you through generating your secret API key, configuring requests, preventing duplicate charges using Idempotency keys, and claiming your reseller deposit incentives.

---

## 1. Generating Your SoneBoost API Key

### Step-by-Step Setup
1. Log in to your account at **[SoneBoost.com](https://soneboost.com)**.
2. Open the left sidebar menu and navigate to **API**.
3. Under the **API Key** section, click **Generate Key** (or *Re-generate* if resetting an existing key).
4. Copy your secret API key and store it securely in your application’s environment variables (`.env`).

> **Security Warning:**
> - Never expose your API key in public GitHub repositories, client-side JavaScript, or URL query parameters.
> - Send your secret key **only** inside the POST body over HTTPS.

---

## 2. API Key Generation Perks & Email Rules

Generating an API key automatically triggers background system events for your account:

- **Setup & Onboarding Emails:** Generating a key queues an automated setup email with developer instructions. Setup emails have a **10-minute cooldown**.
- **Reseller Offer Eligibility:** Generating a key makes your account eligible for exclusive reseller deposit bonuses (such as the `SONERESELLER` 20% deposit promo code). Offer emails are limited to **one per 24 hours**.
- **Privacy Protection:** Your secret API key is **never** sent via email; it is displayed strictly within your authenticated SoneBoost dashboard.

---

## 3. Standard Endpoint & Request Format

All API requests must be sent as `POST` requests over secure HTTPS to the v2 endpoint:

- **Base Endpoint:** `https://soneboost.com/api/v2`
- **HTTP Method:** `POST`
- **Content-Type:** `application/x-www-form-urlencoded`
- **Response Format:** JSON

---

## 4. Reliable Order Submission (Idempotency Key Safeguard)

To prevent double-charging or duplicate orders during network timeouts, SoneBoost supports deterministic request replay protection via **Idempotency Keys**.

### Idempotency Key Rules
- Generate a unique string containing **8 to 128 ASCII characters** (letters, digits, dots, underscores, colons, or hyphens) per new order (e.g., a UUID v4).
- Send it as an HTTP Header (`Idempotency-Key: YOUR_UUID`) or as `idempotency_key` in your `POST` body.
- If you retry a request after a network timeout using the **same Idempotency Key and identical payload**, SoneBoost returns the original recorded Order ID without charging your wallet again.
- Sending a different payload with a previously used Idempotency Key returns an `HTTP 409 Conflict` error.

---

## 5. System Rate Limits & Per-Account Restrictions

SoneBoost enforces request limits to ensure server stability. If your application exceeds these thresholds, the API returns an `HTTP 429 Too Many Requests` status code with a `Retry-After` header.

### Per-Action Account Limits

| Action | Account Limit | Max IDs Per Request | Description |
| :--- | :--- | :--- | :--- |
| `services` | 5 / minute | Full Catalog | Retrieve full eligible service list (save locally) |
| `add` | 20 / minute | 1 Service | Submit a new order |
| `status` | 30 / minute | 100 IDs | Check status (batch comma-separated IDs) |
| `balance` | 30 / minute | N/A | Query current wallet balance |
| `refill` / `cancel` | 5 / minute | 3 IDs | Request automated refill or order cancellation |

### Global Rate Limits
- **Per API Key:** 60 requests / minute
- **Per Source IP:** 120 requests / minute

---

## 6. Code Examples & Quick Start

### 1. Retrieve Service Catalog (`action=services`)
```bash
curl -X POST https://soneboost.com/api/v2 \
  -d "key=YOUR_API_KEY" \
  -d "action=services"
```

### 2. Submit New Order with Idempotency Key (`action=add`)
```bash
curl -X POST https://soneboost.com/api/v2 \
  -H "Idempotency-Key: 9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d" \
  --data-urlencode "key=YOUR_API_KEY" \
  --data-urlencode "action=add" \
  --data-urlencode "service=1" \
  --data-urlencode "link=https://example.com/post" \
  --data-urlencode "quantity=100"
```

### 3. Check Status for Multiple Orders (`action=status`)
```bash
curl -X POST https://soneboost.com/api/v2 \
  -d "key=YOUR_API_KEY" \
  -d "action=status" \
  -d "orders=23501,23502,23503"
```

### 4. Query Wallet Balance (`action=balance`)
```bash
curl -X POST https://soneboost.com/api/v2 \
  -d "key=YOUR_API_KEY" \
  -d "action=balance"
```

---

## 7. HTTP Response Codes

- **HTTP 200 OK:** Request accepted and processed successfully.
- **HTTP 401 Unauthorized:** Missing, incorrect, or disabled API key.
- **HTTP 402 Payment Required:** Insufficient SoneBoost wallet balance.
- **HTTP 409 Conflict:** Idempotency key payload mismatch.
- **HTTP 422 Unprocessable Entity:** Missing parameters or invalid target URL/quantity.
- **HTTP 429 Too Many Requests:** Rate limit exceeded.

---

## 8. Need Technical Assistance?

- **Dashboard Ticket Support:** Log into your [SoneBoost Account](https://soneboost.com) to open a direct support ticket.
- **Telegram Bot Assistant:** Message [@SoneBoost_Bot](https://t.me/SoneBoost_Bot) for mobile inquiries and quick service lookups.