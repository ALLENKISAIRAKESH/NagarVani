import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

# Light Theme Palette
BG_CANVAS = RGBColor(248, 250, 252)     # #F8FAFC
WHITE = RGBColor(255, 255, 255)
SLATE_900 = RGBColor(15, 23, 42)
SLATE_700 = RGBColor(51, 65, 85)
SLATE_500 = RGBColor(100, 116, 139)
SLATE_200 = RGBColor(226, 232, 240)
EMERALD_600 = RGBColor(5, 150, 105)
EMERALD_100 = RGBColor(209, 250, 229)
EMERALD_50 = RGBColor(236, 253, 245)
BLUE_600 = RGBColor(37, 99, 235)
BLUE_50 = RGBColor(239, 246, 255)
AMBER_600 = RGBColor(217, 119, 6)
AMBER_50 = RGBColor(255, 251, 235)


def create_pptx(pptx_path):
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    slides = [
        ("SCALER x WISPR FLOW HACKATHON 2026  |  ROUND 2",
         "NagarVani -- Voice of the City",
         "Voice-First Civic Grievance & Municipal Services Infrastructure for Bharat",
         [
             "Speak naturally in Telugu, Hindi, Hinglish, or English -- zero typing, zero English forms.",
             "AI auto-extracts Department, Landmark & Severity; clusters duplicates within 200m.",
             "Replies aloud with an SLA-bound Ticket ID (NV-1001) & supports voice status queries.",
             "Team Combate: Allenki Sai Rakesh & Mitta Aryan Rupesh (MLRITM, Hyderabad, Telangana)."
         ],
         "4 Languages  |  < 1.2s Latency  |  Rs. 0.15 / Ticket  |  Zero-Key 1-Command Docker"),
        ("THE PROBLEM IN BHARAT",
         "Why 700 Million Citizens Are Locked Out of Civic Apps",
         "Existing municipal portals rely on multi-step English typing, leaving 95% of hazards unreported.",
         [
             "TODAY (Broken): Portals & dropdowns only in formal English with 15+ mandatory fields & CAPTCHAs.",
             "TODAY (Broken): 95% under-reporting; human call centers cost Rs. 25-40/call and drop calls.",
             "NAGARVANI (20s): Mother-tongue speech intake with zero form fields & smart 200m deduplication.",
             "NAGARVANI (20s): Replies aloud in native language with Ticket ID & live SLA tracking."
         ],
         "Replaces a 10-minute English form with a 15-second spoken message anyone can send."),
        ("HOW IT WORKS (CORE FLOW)",
         "End-to-End Voice Pipeline: From Speech to Repair",
         "One complete flow that works end to end -- spoken complaint, triage, dispatch, and spoken reply.",
         [
             "Step 1 -- Citizen Speaks: Tap mic and speak in Telugu, Hindi, Hinglish, or English.",
             "Step 2 -- Voice NLP Parser: Detects language & extracts Department, Landmark & Severity.",
             "Step 3 -- Cluster & SLA: Merges 200m duplicates; assigns 12h / 24h / 48h SLA clock.",
             "Step 4 -- Spoken Reply: Confirms Ticket NV-1002 aloud & answers voice status checks anytime."
         ],
         "Two-way voice loop: Speak to report, listen for confirmation, speak anytime to track repair."),
        ("WORKING PROTOTYPE SCREENS",
         "Three Connected Views Built & Running on Port 8000",
         "Citizen Voice Portal, Municipal Ward Triage Console, and Municipal Analytics.",
         [
             "1. Citizen Voice Portal: Mic language selector (Hindi/Telugu/English), waveform, spoken TTS card.",
             "2. Voice Status Tracker: Dedicated mic + input to ask 'Mera ticket NV-1001 ka status kya hai?'",
             "3. Ward Triage Console: Live feed sorted by SLA urgency, duplicate upvote badges, 1-click Resolve.",
             "4. Municipal Analytics: 100% voice-captured KPIs, resolution rate %, critical alerts, ward load."
         ],
         "Light-theme responsive UI backed by FastAPI + SQLite WAL + automated test suite."),
        ("TARGET USERS & MARKET",
         "Serving 700M+ Citizens & 4,500+ Urban Local Bodies",
         "Built for everyday Indians who notice hazards first, and municipal bodies mandated to fix them.",
         [
             "Everyday Citizens & Seniors: Homemakers, elderly citizens, vernacular speakers (700M+).",
             "Commuters & Gig Workers: Auto drivers, delivery riders, vendors reporting hazards in 15s.",
             "Municipal Ward Officers & ULBs: 4,500+ Urban Local Bodies & 250,000+ Gram Panchayats.",
             "Market Opportunity: Rs. 12,000 Cr/yr civic operations spend aligned with Digital India & Bhashini."
         ],
         "Democratizes civic infrastructure for every non-English smartphone user across India."),
        ("SYSTEM ARCHITECTURE",
         "Lightweight, Resilient & Zero-Key Ready Stack",
         "Modular FastAPI + Web Speech + Vernacular NLP architecture built for 1-command Docker.",
         [
             "Layer 1 (UI): Web Speech API (hi-IN/te-IN/en-IN), live waveform, TTS playback, light Ward Console.",
             "Layer 2 (NLP): Wispr Flow ASR / Browser Speech + Telugu-Hindi-English detector & entity parser.",
             "Layer 3 (Core): 200m spatial deduplication, 12h/24h/48h SLA engine, spoken query generator.",
             "Layer 4 (Infra): SQLite WAL / PostGIS ready, Docker Compose on port 8000, zero-key local fallback."
         ],
         "Runs with `docker compose up` with zero API keys; upgrades seamlessly when cloud keys are set."),
        ("DEPENDENCIES, COSTS & RISK MITIGATION",
         "Sub-Rs. 0.15 Unit Economics & Resilient Fallbacks",
         "99.4% cheaper than Rs. 25-40 human call centers, with built-in zero-key fallbacks.",
         [
             "Speech ASR (Wispr Flow / Web Speech): Rs. 0.08 / 15s clip -> Browser Web Speech fallback.",
             "Entity NLP (Gemini Flash / Local Rules): Rs. 0.04 / parse -> Deterministic phonetic NLP (Rs. 0).",
             "Voice Reply TTS (SpeechSynthesis / Neural): Rs. 0.00 native TTS -> Native te-IN/hi-IN/en-IN voices.",
             "Total Unit Cost: < Rs. 0.15 / ticket vs. Rs. 25-40 / call at traditional municipal call centers."
         ],
         "Zero-Key Guarantee: Every cloud dependency has a local fallback so service never stops."),
        ("LAUNCH PLAN & TEAM COMBATE",
         "Phased Rollout: Hyderabad Ward Pilot to Pan-India B2G SaaS",
         "Clear go-to-market plan starting with GHMC Ward 108, scaling via WhatsApp & ICCCs.",
         [
             "Phase 1 (Months 1-3): GHMC Ward 108 (Kukatpally) & Ward 112 (Madhapur) pilot + WhatsApp Voice Bot.",
             "Phase 2 (Months 4-8): Telangana MA&UD partnership; 1913 helpline & 10 Smart City ICCCs.",
             "Phase 3 (Months 9-18): 100+ ULBs & MeeSeva/CSC rural voice kiosks (Rs. 50,000/ward/yr B2G SaaS).",
             "Team Combate: Allenki Sai Rakesh & Mitta Aryan Rupesh (B.Tech CSE, MLRITM, Hyderabad)."
         ],
         "Public GitHub + 1-Command Docker + 7/7 Passing Tests + Light-Theme Prototype Ready.")
    ]

    for idx, (tag, title, subtitle, bullets, takeaway) in enumerate(slides, 1):
        slide = prs.slides.add_slide(blank)

        # Light canvas background
        bg = slide.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_CANVAS
        bg.line.fill.background()

        # Top emerald bar
        bar = slide.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(0.1))
        bar.fill.solid()
        bar.fill.fore_color.rgb = EMERALD_600
        bar.line.fill.background()

        # Tag pill
        pill = slide.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.7), Inches(0.32), Inches(5.4), Inches(0.36))
        pill.fill.solid()
        pill.fill.fore_color.rgb = EMERALD_50
        pill.line.color.rgb = EMERALD_100
        ptf = pill.text_frame
        p0 = ptf.paragraphs[0]
        p0.text = f"  {tag}"
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = EMERALD_600

        # Slide counter
        sc = slide.shapes.add_textbox(Inches(11.3), Inches(0.34), Inches(1.4), Inches(0.35))
        sp = sc.text_frame.paragraphs[0]
        sp.text = f"SLIDE {idx:02d} / 08"
        sp.font.size = Pt(10)
        sp.font.bold = True
        sp.font.color.rgb = SLATE_500

        # Title & subtitle
        tx_title = slide.shapes.add_textbox(Inches(0.7), Inches(0.8), Inches(11.9), Inches(0.65))
        p2 = tx_title.text_frame.paragraphs[0]
        p2.text = title
        p2.font.size = Pt(26)
        p2.font.bold = True
        p2.font.color.rgb = SLATE_900

        tx_sub = slide.shapes.add_textbox(Inches(0.7), Inches(1.38), Inches(11.9), Inches(0.45))
        p3 = tx_sub.text_frame.paragraphs[0]
        p3.text = subtitle
        p3.font.size = Pt(13)
        p3.font.color.rgb = SLATE_500

        # 4 visual cards (2x2 grid)
        positions = [
            (0.7, 1.98, 5.8, 1.95, BLUE_50, BLUE_600),
            (6.8, 1.98, 5.8, 1.95, EMERALD_50, EMERALD_600),
            (0.7, 4.15, 5.8, 1.95, AMBER_50, AMBER_600),
            (6.8, 4.15, 5.8, 1.95, EMERALD_50, EMERALD_600),
        ]
        for b_text, (cx, cy, cw, ch, fill_c, acc_c) in zip(bullets, positions):
            card = slide.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(cy), Inches(cw), Inches(ch))
            card.fill.solid()
            card.fill.fore_color.rgb = WHITE
            card.line.color.rgb = SLATE_200

            stripe = slide.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.RECTANGLE, Inches(cx), Inches(cy), Inches(0.12), Inches(ch))
            stripe.fill.solid()
            stripe.fill.fore_color.rgb = acc_c
            stripe.line.fill.background()

            tb = slide.shapes.add_textbox(Inches(cx + 0.25), Inches(cy + 0.22), Inches(cw - 0.4), Inches(ch - 0.4))
            tf = tb.text_frame
            tf.word_wrap = True
            p_b = tf.paragraphs[0]
            p_b.text = b_text
            p_b.font.size = Pt(13.5)
            p_b.font.color.rgb = SLATE_700

        # Takeaway footer strip
        banner = slide.shapes.add_shape(pptx.enum.shapes.MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.7), Inches(6.45), Inches(11.9), Inches(0.55))
        banner.fill.solid()
        banner.fill.fore_color.rgb = EMERALD_50
        banner.line.color.rgb = EMERALD_100
        tx_ban = slide.shapes.add_textbox(Inches(0.9), Inches(6.54), Inches(11.5), Inches(0.38))
        p_ban = tx_ban.text_frame.paragraphs[0]
        p_ban.text = f"KEY TAKEAWAY:  {takeaway}"
        p_ban.font.size = Pt(11.5)
        p_ban.font.bold = True
        p_ban.font.color.rgb = EMERALD_600

    prs.save(pptx_path)
    print(f"Created light-theme PPTX: {pptx_path}")


if __name__ == "__main__":
    create_pptx(r"R:\Scaler X WFlow\NagarVani_Pitch_Deck.pptx")
