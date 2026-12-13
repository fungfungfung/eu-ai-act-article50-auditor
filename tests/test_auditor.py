"""Comprehensive unit tests for EU AI Act Article 50 Website Compliance Auditor."""

from __future__ import annotations

import json
import unittest

from src.auditor import audit_html, discover_policy_links, normalize_url


class TestEuAiActArticle50Auditor(unittest.TestCase):
    def test_clean_non_ai_website_scores_100(self) -> None:
        html = """
        <!doctype html>
        <html>
          <head><title>Bavarian Bakery</title></head>
          <body>
            <h1>Fresh Sourdough Bread in Munich</h1>
            <p>Visit our bakery daily from 7 AM to 6 PM. Handcrafted organic loaves and pastries.</p>
            <a href="/privacy">Privacy Policy</a>
          </body>
        </html>
        """
        report = audit_html("https://bakery.example.de", html)
        self.assertEqual(report["compliance_score"], 100)
        self.assertEqual(report["grade"], "A")
        self.assertEqual(report["risk_level"], "low")
        self.assertEqual(report["findings_count"], 0)
        self.assertFalse(report["privacy_policy_fallacy"])

    def test_undisclosed_chatbot_with_privacy_policy_fallacy(self) -> None:
        html = """
        <html>
          <head>
            <script src="https://www.chatbase.co/embed.min.js" defer></script>
          </head>
          <body>
            <h1>Enterprise SaaS Platform</h1>
            <p>Need help? Click the chat icon below to talk to our team anytime.</p>
            <footer><a href="/privacy-policy">Privacy Policy</a></footer>
          </body>
        </html>
        """
        privacy_html = """
        <html><body>
          <h1>Privacy Policy</h1>
          <p>We use artificial intelligence and large language model chatbots to answer support queries.</p>
        </body></html>
        """
        links = discover_policy_links("https://saas.example.eu", html)
        self.assertEqual(links, ["https://saas.example.eu/privacy-policy"])

        report = audit_html(
            "https://saas.example.eu",
            html,
            policy_pages=[{"url": "https://saas.example.eu/privacy-policy", "html": privacy_html}],
            compact_output=False,
        )
        codes = {f["code"] for f in report["findings"]}
        self.assertIn("ART50_1_UNDISCLOSED_AI_CHATBOT", codes)
        self.assertIn("ART50_1_PRIVACY_POLICY_FALLACY", codes)
        self.assertTrue(report["privacy_policy_fallacy"])
        self.assertEqual(report["ai_chatbots_detected"], ["Chatbase AI Chatbot"])
        self.assertEqual(report["compliance_score"], 55)
        self.assertEqual(report["grade"], "D")
        self.assertIn("details", report)

    def test_compliant_chatbot_with_german_upfront_disclosure(self) -> None:
        html = """
        <html>
          <head><script src="https://widget.intercom.io/widget/abc123"></script></head>
          <body>
            <h1>Willkommen bei FinTech GmbH</h1>
            <p>Hinweis: Sie kommunizieren mit einer KI in unserem Support-Chat.</p>
          </body>
        </html>
        """
        report = audit_html("https://fintech.example.de", html)
        codes = {f["code"] for f in report["findings"]}
        self.assertIn("ART50_1_CHATBOT_DISCLOSURE_FOUND", codes)
        self.assertNotIn("ART50_1_UNDISCLOSED_AI_CHATBOT", codes)
        self.assertTrue(report["upfront_chatbot_disclosure_found"])
        self.assertEqual(report["compliance_score"], 100)
        self.assertEqual(report["findings_count"], 0)

    def test_synthetic_avatar_without_label_or_c2pa_marking(self) -> None:
        html = """
        <html>
          <body>
            <h1>Product Demo</h1>
            <iframe src="https://share.synthesia.io/embeds/videos/12345"></iframe>
            <p>Watch our CEO explain the new pricing plans.</p>
          </body>
        </html>
        """
        report = audit_html("https://demo.example.com", html)
        codes = {f["code"] for f in report["findings"]}
        self.assertIn("ART50_4_UNLABELED_SYNTHETIC_MEDIA", codes)
        self.assertIn("ART50_2_MISSING_MACHINE_READABLE_MARKING", codes)
        self.assertEqual(report["synthetic_media_tools_detected"], ["Synthesia AI Video Avatar"])
        self.assertEqual(report["compliance_score"], 55)

    def test_synthetic_avatar_with_label_and_iptc_json_ld(self) -> None:
        html = """
        <html>
          <head>
            <script type="application/ld+json">
            {
              "@context": "https://schema.org",
              "@type": "VideoObject",
              "name": "AI Explainer",
              "digitalSourceType": "https://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"
            }
            </script>
          </head>
          <body>
            <iframe src="https://app.heygen.com/embeds/xyz"></iframe>
            <p>Note: This presenter video is AI-generated.</p>
          </body>
        </html>
        """
        report = audit_html("https://compliant-media.example.eu", html)
        self.assertTrue(report["synthetic_content_label_found"])
        self.assertTrue(report["machine_readable_ai_marking_found"])
        self.assertEqual(report["compliance_score"], 100)
        self.assertEqual(report["findings_count"], 0)

    def test_undisclosed_emotion_recognition_sdk_critical(self) -> None:
        html = """
        <html>
          <head><script src="https://ai-sdk.morphcast.com/v1.16/ai-sdk.js"></script></head>
          <body>
            <h1>Interactive Video Survey</h1>
            <p>Please enable your webcam to begin the survey.</p>
          </body>
        </html>
        """
        report = audit_html("https://survey.example.eu", html)
        codes = {f["code"] for f in report["findings"]}
        self.assertIn("ART50_3_UNDISCLOSED_EMOTION_BIOMETRIC", codes)
        self.assertEqual(report["emotion_biometric_tools_detected"], ["MorphCast Emotion AI"])
        self.assertEqual(report["compliance_score"], 60)

    def test_public_interest_news_with_ai_generator_and_no_editorial_oversight(self) -> None:
        html = """
        <html>
          <head>
            <meta name="generator" content="ChatGPT AutoPublisher 2.0">
            <script type="application/ld+json">
            {"@context": "https://schema.org", "@type": "NewsArticle", "headline": "City Health Policy Update"}
            </script>
          </head>
          <body>
            <h1>City Health Policy Update</h1>
            <p>New municipal public health guidance takes effect Monday morning across all districts.</p>
          </body>
        </html>
        """
        report = audit_html("https://news.example.eu/health", html)
        codes = {f["code"] for f in report["findings"]}
        self.assertIn("ART50_4_PUBLIC_INTEREST_AI_TEXT", codes)
        self.assertEqual(report["compliance_score"], 80)

    def test_spa_shell_emits_technical_note_and_compact_output_stays_small(self) -> None:
        html = """
        <html><body><div id="root"></div><script src="/bundle.js"></script></body></html>
        """
        report = audit_html("https://spa.example.com", html, compact_output=True)
        codes = {f["code"] for f in report["findings"]}
        self.assertIn("TECH_JS_SPA_DETECTED", codes)
        self.assertNotIn("details", report)
        # Verify compact JSON output stays lightweight for LLM/MCP context windows
        self.assertLess(len(json.dumps(report)), 2000)

    def test_normalize_url(self) -> None:
        self.assertEqual(normalize_url("example.com"), "https://example.com")
        self.assertEqual(normalize_url("http://example.com"), "http://example.com")
        self.assertEqual(normalize_url("  "), "")


if __name__ == "__main__":
    unittest.main()
