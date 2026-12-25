# EU AI Act Article 50 Website Compliance Auditor (MCP Ready)

> **Quick Start ($0 to try):** Apify Free accounts include **$5/month free credit** (~250 free URL audits at $0.02/URL). Click **Start** with the prefilled demo URL (`https://www.intercom.com`) for a full JSON report in ~5 seconds, or try our instant browser checker at https://eu-compliance-suite-api-w9d7.vercel.app/eu-ai-act-checker.

Automatically audit any website—or bulk list of client domains—for **EU AI Act Article 50 transparency and disclosure compliance** (enforced since **August 2, 2026**, with the machine-readable marking grace period ended **December 2, 2026**).

Non-compliance with Article 50 carries administrative fines of up to **€15 million or 3% of total worldwide annual turnover** (Article 99(4)).

Built to run fast (no heavy headless browser overhead) and engineered from the ground up for **AI Agents & MCP (`mcp.apify.com`)**, **DPOs / Legal Compliance Teams**, and **B2B Web / Compliance Agencies**.

---

## What Questions Can This Actor Answer? (MCP / AI Agent Friendly)

Connect this Actor via **Apify MCP** to Claude, Cursor, ChatGPT, or n8n to answer questions like:
- *"Audit `https://example.com` for EU AI Act Article 50 compliance."*
- *"Does this SaaS website embed an AI chatbot (Intercom Fin, Chatbase, Voiceflow, Drift, Zendesk) without an upfront AI disclosure?"*
- *"Is this website committing the 'Privacy Policy Fallacy' by hiding AI notices inside its Privacy Policy instead of at the point of interaction?"*
- *"Screen these 200 European client domains for undisclosed AI chatbots, synthetic avatars (Synthesia, HeyGen, D-ID), and missing C2PA/IPTC markings."*

---

## What It Checks (Article 50 Coverage)

| EU AI Act Provision | What This Auditor Inspects |
| --- | --- |
| **Article 50(1) — Direct AI Interaction** | Detects 20+ AI chatbot & voice widget SDKs (Intercom/Fin, Zendesk AI, Drift, Tidio/Lyro, Chatbase, Voiceflow, Botpress, Ada, Forethought, HubSpot Breeze, Sierra, Decagon, ElevenLabs ConvAI, Dify, etc.) and checks for upfront, multilingual (EN/DE/FR/ES/IT/NL) AI interaction disclosures. |
| **Privacy Policy Fallacy Check** | Automatically discovers and inspects linked Privacy Policy / Legal / AI Disclosure pages. Flags a **high-severity violation** if AI is mentioned in legal pages while missing at the point of interaction. |
| **Article 50(2) — Machine-Readable Markings** | Scans HTML `<meta>` tags, `<link>` tags, media attributes, and JSON-LD Schema for C2PA Content Credentials, IPTC `digitalSourceType` (`trainedAlgorithmicMedia`), and AI provenance metadata. |
| **Article 50(3) — Emotion Recognition & Biometric Categorization** | Detects frontend emotion/expression/biometric SDKs (MorphCast, Affectiva, Hume AI, Realeyes, face-api.js) and verifies pre-exposure notice language. |
| **Article 50(4) — Deepfakes & Public-Interest Text** | Detects synthetic AI video/avatar embeds (Synthesia, HeyGen, D-ID, Tavus, Colossyan) without human-readable AI labels, plus public-interest `NewsArticle` / `MedicalWebPage` schemas with AI generator signals lacking human editorial oversight statements. |

---

## Input Example

### Single URL (Best for MCP / AI Agents)
```json
{
  "url": "https://example.com",
  "checkPolicyPages": true,
  "compactOutput": true
}
```

### Bulk Domain Screening (Best for Compliance Agencies & Outbound Lead Gen)
```json
{
  "urls": [
    "https://acme-saas.eu",
    "https://shop-example.de",
    "https://news-portal.fr"
  ],
  "checkPolicyPages": true,
  "compactOutput": false,
  "maxConcurrency": 10
}
```

---

## Output Example (Low-Token MCP JSON)

```json
{
  "url": "https://acme-saas.eu",
  "status": "ok",
  "http_status": 200,
  "audited_at": "2026-12-13T05:00:00+00:00",
  "compliance_score": 55,
  "grade": "D",
  "risk_level": "high",
  "ai_chatbots_detected": ["Chatbase AI Chatbot"],
  "synthetic_media_tools_detected": [],
  "emotion_biometric_tools_detected": [],
  "upfront_chatbot_disclosure_found": false,
  "synthetic_content_label_found": false,
  "machine_readable_ai_marking_found": false,
  "privacy_policy_fallacy": true,
  "findings_count": 2,
  "findings": [
    {
      "code": "ART50_1_UNDISCLOSED_AI_CHATBOT",
      "article": "Article 50(1)",
      "severity": "critical",
      "title": "AI chatbot / messaging widget detected without upfront AI disclosure",
      "description": "Detected interactive chat/AI widget (Chatbase AI Chatbot) on the page, but found no clear, upfront disclosure informing visitors they are interacting with an AI system.",
      "remediation": "Display an unmistakable disclosure before or at the start of the conversation (e.g., 'You are chatting with an AI virtual assistant'). Do not rely on disclaimers buried in the Privacy Policy.",
      "evidence": ["Chatbase AI Chatbot: www.chatbase.co/embed"]
    },
    {
      "code": "ART50_1_PRIVACY_POLICY_FALLACY",
      "article": "Article 50(1)",
      "severity": "high",
      "title": "Privacy Policy Fallacy: AI disclosed only in legal pages, not at interaction point",
      "description": "AI usage is referenced in a linked Privacy/Terms page, but no upfront notice was detected on the page hosting the chatbot widget.",
      "remediation": "Surface the AI interaction notice directly inside the chat launcher greeting or immediately adjacent to the interactive widget.",
      "evidence": ["https://acme-saas.eu/privacy"]
    }
  ],
  "regulation": {
    "name": "Regulation (EU) 2024/1689 (EU AI Act)",
    "article": "Article 50",
    "enforced_since": "2026-08-02",
    "max_penalty": "Up to EUR 15,000,000 or 3% of total worldwide annual turnover (Article 99(4))"
  }
}
```

---

## Pricing (Pay-Per-Event)

You only pay for successfully audited URLs (`url-audited` event). Failed/unreachable domains are **not charged**.

---

## Disclaimer

This tool performs automated technical pre-screening based on publicly observable HTML, embedded scripts, structured metadata, and linked legal pages. It is designed to accelerate compliance discovery and lead qualification and does **not** constitute formal legal advice.
