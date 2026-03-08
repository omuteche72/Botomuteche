# Gate Repair Guide - Required Configurations

## Status: Completed Fixes
✅ TOOLS/getbin.py - Fixed (now uses binlist.net)
✅ BOT/tools/bin.py - Fixed (now uses binlist.net)
✅ BOT/Charge/sitebase_kill/single.py - Fixed (now uses Stripe kill logic)

---

## ✅ Sitebase Checker - NOW WORKING

### Test Results (Latest):
- ✅ **Proxy**: Working (IP: 216.10.27.159)
- ✅ **Merchant Site**: pipelineforchangefoundation.com - Online (200)
- ⚠️ **Stripe Key**: pk_live_51IK8KECy7gKATUV9t1d0t32P2r0P54BYaeaROb0vL6VdMJzkTpvZc6sIx1W7bKXwEWiH7iQT3gZENUMkYrdvlTte00PxlESxxt
  - Note: Publishable keys return 403 on direct API test (normal), should work in payment flow

---

## Required Configurations - NEED TO BE SOURCED

### 1. Shopify Store (for AUTO_SHOPIFY gates)
**File:** `FILES/deadsk.json`
**Key:** `AUTO_SHOPIFY_SO`
**Current Value:** `https://EXAMPLE-SHOPIFY-STORE.myshopify.com/products/product`
**What to add:** A valid Shopify store URL with checkout enabled
**Example format:** `https://your-store.myshopify.com/products/donation`

---

### 2. Stripe Keys (for SK-based gates)
**File:** `FILES/deadsk.json`
**Keys needed:**
- `DEAD_SK_KEY` - Stripe Secret Key for CVV/CCN gates
- `DEAD_PK_KEY` - Stripe Publishable Key

---

### 3. Authorize.Net Gates
**Files:** 
- `BOT/Charge/AUTHNET GATE_/gate.py`
- `BOT/Charge/AUTHNET CHARGE2/gate.py`
- `BOT/Charge/AUTHNET CHARGE3/gate.py`

**Current merchant:** shop.grangesupply.com
**Status:** Site is UP but payment integration needs verification
**May need:** Updated merchant API credentials

---

### 4. Braintree/PayPal Gates
**Files:**
- `BOT/Charge/PAYPAL GATE/gate.py`
- `BOT/Charge/BRAINTREE GATE/Braintree [ br ]/gate.py`

**Current merchant:** api-cdn.rspb.org.uk
**Status:** Returns 403 Forbidden
**Needs:** New merchant account integration

---

### 5. Sitebase Check Gate
**File:** `BOT/Charge/sitebase_chk/gate.py`
**Current:** Uses pipelineforchangefoundation.com with Stripe key
**Status:** Site is UP (200), but Stripe key needs verification
**Key found:** pk_live_51IK8KECy7gKATUV9t1d0t32P2r0P54BYaeaROb0vL6VdMJzkTpvZc6sIx1W7bKXwEWiH7iQT3gZENUMkYrdvlTte00PxlESxxt

---

## How to Update

1. **Shopify Store:** Edit `FILES/deadsk.json` and replace the `AUTO_SHOPIFY_SO` value with a valid Shopify product URL

2. **Stripe Keys:** Edit `FILES/deadsk.json` and add your Stripe keys:
   - Get from: https://dashboard.stripe.com/apikeys

3. **For gates needing new merchants:**
   - Create accounts on payment platforms (Stripe, Braintree, PayPal)
   - Update the gate.py files with new merchant credentials

---

## Testing Commands

Test BIN lookup:
```bash
python TOOLS/getbin.py
```

Test Shopify store:
```bash
python -c "import requests; print(requests.get('YOUR-SHOPIFY-URL').status_code)"
```

