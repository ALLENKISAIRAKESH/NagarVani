import os
import fitz

# Light Theme Palette (0..1 RGB floats)
BG_CANVAS = (248 / 255, 250 / 255, 252 / 255)      # #F8FAFC
WHITE = (1.0, 1.0, 1.0)                            # #FFFFFF
SLATE_900 = (15 / 255, 23 / 255, 42 / 255)         # #0F172A
SLATE_700 = (51 / 255, 65 / 255, 85 / 255)         # #334155
SLATE_500 = (100 / 255, 116 / 255, 139 / 255)      # #64748B
SLATE_200 = (226 / 255, 232 / 255, 240 / 255)      # #E2E8F0
SLATE_100 = (241 / 255, 245 / 255, 249 / 255)      # #F1F5F9

EMERALD_600 = (5 / 255, 150 / 255, 105 / 255)      # #059669
EMERALD_500 = (16 / 255, 185 / 255, 129 / 255)     # #10B981
EMERALD_100 = (209 / 255, 250 / 255, 229 / 255)    # #D1FAE5
EMERALD_50 = (236 / 255, 253 / 255, 245 / 255)     # #ECFDF5

BLUE_600 = (37 / 255, 99 / 255, 235 / 255)         # #2563EB
BLUE_100 = (219 / 255, 234 / 255, 254 / 255)       # #DBEAFE
BLUE_50 = (239 / 255, 246 / 255, 255 / 255)        # #EFF6FF

AMBER_600 = (217 / 255, 119 / 255, 6 / 255)        # #D97706
AMBER_100 = (254 / 255, 243 / 255, 199 / 255)      # #FEF3C7
AMBER_50 = (255 / 255, 251 / 255, 235 / 255)       # #FFFBEB

ROSE_600 = (225 / 255, 29 / 255, 72 / 255)         # #E11D48
ROSE_100 = (255 / 255, 228 / 255, 230 / 255)       # #FFE4E6
ROSE_50 = (255 / 255, 241 / 255, 242 / 255)        # #FFF1F2

PURPLE_600 = (124 / 255, 58 / 255, 237 / 255)      # #7C3AED
PURPLE_50 = (245 / 255, 243 / 255, 255 / 255)      # #F5F3FF

W, H = 960, 540


def draw_header(page, slide_num, tag, title, subtitle):
    page.draw_rect(fitz.Rect(0, 0, W, H), color=None, fill=BG_CANVAS)
    # Soft top accent bar
    page.draw_rect(fitz.Rect(0, 0, W, 6), color=None, fill=EMERALD_600)
    # Pill tag
    tag_rect = fitz.Rect(45, 22, 315, 42)
    page.draw_rect(tag_rect, color=EMERALD_100, fill=EMERALD_50, width=1, radius=0.2)
    page.insert_text(fitz.Point(55, 35), tag, fontsize=9, fontname="hebo", color=EMERALD_600)
    # Slide counter
    page.insert_text(fitz.Point(W - 105, 35), f"SLIDE {slide_num:02d} / 08", fontsize=9, fontname="hebo", color=SLATE_500)
    # Title & Subtitle
    page.insert_text(fitz.Point(45, 72), title, fontsize=22, fontname="hebo", color=SLATE_900)
    page.insert_text(fitz.Point(45, 93), subtitle, fontsize=11, fontname="helv", color=SLATE_500)


def draw_footer(page, takeaway):
    # Takeaway light strip
    bar = fitz.Rect(45, H - 54, W - 45, H - 24)
    page.draw_rect(bar, color=EMERALD_100, fill=EMERALD_50, width=1, radius=0.15)
    page.draw_circle(fitz.Point(62, H - 39), 5, color=EMERALD_600, fill=EMERALD_600)
    page.insert_text(fitz.Point(75, H - 35), takeaway, fontsize=9.5, fontname="hebo", color=EMERALD_600)
    page.insert_text(fitz.Point(45, H - 10), "NagarVani  |  Scaler x Wispr Flow Build for Bharat  |  Team Combate (MLRITM, Hyderabad)", fontsize=8, fontname="helv", color=SLATE_500)


def draw_arrow_right(page, x1, y, x2, color=EMERALD_600):
    page.draw_line(fitz.Point(x1, y), fitz.Point(x2 - 6, y), color=color, width=2)
    page.draw_polyline([fitz.Point(x2 - 8, y - 5), fitz.Point(x2, y), fitz.Point(x2 - 8, y + 5)], color=color, width=2)


def draw_mic_illustration(page, cx, cy):
    # Concentric soft voice rings
    page.draw_circle(fitz.Point(cx, cy), 82, color=EMERALD_100, fill=EMERALD_50, width=1.5)
    page.draw_circle(fitz.Point(cx, cy), 58, color=EMERALD_100, fill=WHITE, width=1.5)
    page.draw_circle(fitz.Point(cx, cy), 38, color=EMERALD_600, fill=EMERALD_600, width=1)
    # Mic capsule inside circle
    page.draw_rect(fitz.Rect(cx - 8, cy - 17, cx + 8, cy + 5), color=WHITE, fill=WHITE, radius=0.45)
    page.draw_line(fitz.Point(cx, cy + 8), fitz.Point(cx, cy + 18), color=WHITE, width=2.5)
    page.draw_line(fitz.Point(cx - 10, cy + 18), fitz.Point(cx + 10, cy + 18), color=WHITE, width=2.5)
    # Soundwaves
    for dx, h in [(-96, 18), (-106, 28), (-116, 14), (96, 18), (106, 28), (116, 14)]:
        page.draw_line(fitz.Point(cx + dx, cy - h), fitz.Point(cx + dx, cy + h), color=EMERALD_500, width=3)


def build_slide_1(doc):
    page = doc.new_page(width=W, height=H)
    page.draw_rect(fitz.Rect(0, 0, W, H), color=None, fill=BG_CANVAS)
    page.draw_rect(fitz.Rect(0, 0, W, 8), color=None, fill=EMERALD_600)

    # Top badge
    page.draw_rect(fitz.Rect(50, 32, 360, 54), color=EMERALD_100, fill=EMERALD_50, width=1, radius=0.25)
    page.insert_text(fitz.Point(62, 46), "SCALER x WISPR FLOW HACKATHON 2026  |  ROUND 2", fontsize=9, fontname="hebo", color=EMERALD_600)

    # Left Hero Copy
    page.insert_text(fitz.Point(50, 108), "NagarVani", fontsize=40, fontname="hebo", color=SLATE_900)
    page.insert_text(fitz.Point(50, 134), "Voice of the City  --  Voice-First Civic Services for Bharat", fontsize=15, fontname="hebo", color=EMERALD_600)

    desc_box = fitz.Rect(50, 152, 545, 245)
    page.insert_textbox(
        desc_box,
        "Citizens speak naturally in Telugu, Hindi, Hinglish, or English to report potholes, broken streetlights, open drains, and water leaks. NagarVani eliminates English web forms, classifies the ward department, clusters nearby duplicates, and speaks back an SLA-bound Ticket ID in under 1.5 seconds.",
        fontsize=11.5, fontname="helv", color=SLATE_700, lineheight=1.45
    )

    # Team Card
    team_card = fitz.Rect(50, 260, 545, 355)
    page.draw_rect(team_card, color=SLATE_200, fill=WHITE, width=1, radius=0.1)
    page.insert_text(fitz.Point(68, 282), "TEAM COMBATE  |  PUBLIC INFRASTRUCTURE & CIVIC SERVICES", fontsize=9.5, fontname="hebo", color=BLUE_600)
    page.insert_text(fitz.Point(68, 304), "Members:  Allenki Sai Rakesh  &  Mitta Aryan Rupesh", fontsize=11, fontname="hebo", color=SLATE_900)
    page.insert_text(fitz.Point(68, 324), "College:  Marri Laxman Reddy Institute of Technology & Management (MLRITM)", fontsize=10, fontname="helv", color=SLATE_700)
    page.insert_text(fitz.Point(68, 342), "State:    Telangana   |   Zero Secret Keys Required   |   One-Command Docker", fontsize=10, fontname="helv", color=SLATE_500)

    # Right Pictorial Illustration
    illus_card = fitz.Rect(580, 75, W - 45, 355)
    page.draw_rect(illus_card, color=EMERALD_100, fill=WHITE, width=1.5, radius=0.08)
    draw_mic_illustration(page, 758, 190)

    # Speech bubble cards inside illustration
    b1 = fitz.Rect(600, 285, 750, 338)
    page.draw_rect(b1, color=BLUE_100, fill=BLUE_50, width=1, radius=0.12)
    page.insert_textbox(fitz.Rect(608, 291, 742, 333), '"KPHB Phase 3 lo streetlight velagadam ledu..."', fontsize=9, fontname="helv", color=BLUE_600, lineheight=1.25)

    b2 = fitz.Rect(765, 285, W - 62, 338)
    page.draw_rect(b2, color=EMERALD_100, fill=EMERALD_50, width=1, radius=0.12)
    page.insert_textbox(fitz.Rect(773, 291, W - 70, 333), 'Ticket NV-1001 Logged! Electrical Dept (24h SLA)', fontsize=9, fontname="hebo", color=EMERALD_600, lineheight=1.25)

    # 4 Bottom Snapshot KPI Cards
    kpis = [
        ("4 Languages", "Telugu, Hindi, Hinglish, English", BLUE_50, BLUE_600),
        ("< 1.2s Latency", "Instant voice-to-ward ticket", EMERALD_50, EMERALD_600),
        ("Rs. 0.15 / Ticket", "99.4% cheaper than call centers", AMBER_50, AMBER_600),
        ("Zero-Key Boot", "1-command Docker Compose", PURPLE_50, PURPLE_600),
    ]
    kw = (W - 95 - 36) / 4
    for i, (big, sub, fill_c, txt_c) in enumerate(kpis):
        x0 = 50 + i * (kw + 12)
        r = fitz.Rect(x0, 385, x0 + kw, 468)
        page.draw_rect(r, color=SLATE_200, fill=fill_c, width=1, radius=0.12)
        page.insert_text(fitz.Point(x0 + 14, 418), big, fontsize=16, fontname="hebo", color=txt_c)
        page.insert_text(fitz.Point(x0 + 14, 442), sub, fontsize=9.5, fontname="helv", color=SLATE_700)

    draw_footer(page, "Speaking is the natural interface of Bharat -- turning everyday voice into accountable municipal repair.")


def build_slide_2(doc):
    page = doc.new_page(width=W, height=H)
    draw_header(page, 2, "THE PROBLEM IN BHARAT", "Why 700 Million Citizens Are Locked Out of Civic Apps",
                "Existing municipal portals rely on multi-step English typing, leaving 95% of neighborhood hazards unreported.")

    # Left Card: TODAY (Broken Flow)
    left = fitz.Rect(45, 118, 465, 465)
    page.draw_rect(left, color=ROSE_100, fill=WHITE, width=1.5, radius=0.06)
    page.draw_rect(fitz.Rect(45, 118, 465, 154), color=None, fill=ROSE_50)
    page.insert_text(fitz.Point(65, 141), "TODAY: TYPING & ENGLISH PORTALS (BROKEN)", fontsize=11, fontname="hebo", color=ROSE_600)

    bad_steps = [
        ("1. Language Barrier", "Portals & dropdowns only in formal English."),
        ("2. 15+ Mandatory Fields", "Ward IDs, sub-categories, pin codes, captchas."),
        ("3. 95% Under-Reporting", "Citizens give up; potholes & live wires stay unfixed."),
        ("4. Costly Call Centers", "Human helplines cost Rs. 25-40/call and drop calls."),
    ]
    y = 175
    for head, body in bad_steps:
        box = fitz.Rect(65, y, 445, y + 54)
        page.draw_rect(box, color=ROSE_100, fill=ROSE_50, width=1, radius=0.1)
        page.draw_circle(fitz.Point(84, y + 27), 8, color=ROSE_600, fill=ROSE_600)
        page.insert_text(fitz.Point(81, y + 31), "X", fontsize=10, fontname="hebo", color=WHITE)
        page.insert_text(fitz.Point(102, y + 21), head, fontsize=11, fontname="hebo", color=SLATE_900)
        page.insert_text(fitz.Point(102, y + 40), body, fontsize=9.5, fontname="helv", color=SLATE_700)
        y += 66

    # VS Circle in middle
    page.draw_circle(fitz.Point(480, 290), 18, color=SLATE_200, fill=WHITE, width=1.5)
    page.insert_text(fitz.Point(471, 294), "VS", fontsize=10, fontname="hebo", color=SLATE_700)

    # Right Card: NAGARVANI (Voice-First)
    right = fitz.Rect(495, 118, W - 45, 465)
    page.draw_rect(right, color=EMERALD_100, fill=WHITE, width=1.5, radius=0.06)
    page.draw_rect(fitz.Rect(495, 118, W - 45, 154), color=None, fill=EMERALD_50)
    page.insert_text(fitz.Point(515, 141), "NAGARVANI: VOICE-FIRST INTAKE (20 SECONDS)", fontsize=11, fontname="hebo", color=EMERALD_600)

    good_steps = [
        ("1. Mother-Tongue Speech", "Speak naturally in Telugu, Hindi, Hinglish, English."),
        ("2. Zero Form Fields", "AI auto-extracts Department, Landmark & Severity."),
        ("3. Smart Deduplication", "Clusters nearby reports within 200m to boost priority."),
        ("4. Spoken SLA Tracking", "Replies aloud with Ticket ID & live status updates."),
    ]
    y = 175
    for head, body in good_steps:
        box = fitz.Rect(515, y, W - 65, y + 54)
        page.draw_rect(box, color=EMERALD_100, fill=EMERALD_50, width=1, radius=0.1)
        page.draw_circle(fitz.Point(534, y + 27), 8, color=EMERALD_600, fill=EMERALD_600)
        page.insert_text(fitz.Point(530, y + 31), "+", fontsize=11, fontname="hebo", color=WHITE)
        page.insert_text(fitz.Point(552, y + 21), head, fontsize=11, fontname="hebo", color=SLATE_900)
        page.insert_text(fitz.Point(552, y + 40), body, fontsize=9.5, fontname="helv", color=SLATE_700)
        y += 66

    draw_footer(page, "Key Impact: Replaces a 10-minute English form with a 15-second spoken message anyone can send.")


def build_slide_3(doc):
    page = doc.new_page(width=W, height=H)
    draw_header(page, 3, "HOW IT WORKS (CORE FLOW)", "End-to-End Voice Pipeline: From Speech to Repair",
                "One complete flow that works end to end -- spoken complaint, automated triage, ward dispatch, and spoken confirmation.")

    steps = [
        ("STEP 1", "Citizen Speaks", BLUE_50, BLUE_600,
         "Tap mic and speak in Telugu, Hindi, Hinglish, or English.",
         '"Miyapur X Roads ke paas drain overflow ho raha hai!"'),
        ("STEP 2", "Voice NLP Parser", EMERALD_50, EMERALD_600,
         "Detects language & extracts structured civic entities.",
         "Dept: Sanitation | Landmark: Miyapur X Roads | Critical"),
        ("STEP 3", "Cluster & SLA", AMBER_50, AMBER_600,
         "Checks 200m duplicates; assigns 12h/24h/48h SLA clock.",
         "Auto-assigns Ward Officer + upvotes duplicate cluster"),
        ("STEP 4", "Spoken Reply", PURPLE_50, PURPLE_600,
         "Speaks back Ticket ID & lets citizens query status by voice.",
         '"Ticket NV-1002 darj hua. 12 ghante mein action hoga."'),
    ]

    bw = 195
    gap = 28
    for i, (num, title, fill_c, acc_c, desc, example) in enumerate(steps):
        x0 = 45 + i * (bw + gap)
        card = fitz.Rect(x0, 125, x0 + bw, 355)
        page.draw_rect(card, color=SLATE_200, fill=WHITE, width=1.5, radius=0.06)
        # Top colored header inside card
        page.draw_rect(fitz.Rect(x0, 125, x0 + bw, 162), color=None, fill=fill_c)
        page.draw_circle(fitz.Point(x0 + 22, 144), 11, color=acc_c, fill=acc_c)
        page.insert_text(fitz.Point(x0 + 18, 148), str(i + 1), fontsize=11, fontname="hebo", color=WHITE)
        page.insert_text(fitz.Point(x0 + 40, 148), num, fontsize=10, fontname="hebo", color=acc_c)

        page.insert_text(fitz.Point(x0 + 14, 188), title, fontsize=13.5, fontname="hebo", color=SLATE_900)
        page.insert_textbox(fitz.Rect(x0 + 14, 200, x0 + bw - 14, 265), desc, fontsize=10, fontname="helv", color=SLATE_700, lineheight=1.35)

        ex_box = fitz.Rect(x0 + 12, 272, x0 + bw - 12, 342)
        page.draw_rect(ex_box, color=SLATE_200, fill=fill_c, width=1, radius=0.1)
        page.insert_textbox(fitz.Rect(x0 + 18, 278, x0 + bw - 18, 336), example, fontsize=9, fontname="helv", color=SLATE_900, lineheight=1.3)

        if i < 3:
            draw_arrow_right(page, x0 + bw + 3, 240, x0 + bw + gap - 3, EMERALD_600)

    # Bottom Voice Status Query Illustration Strip
    q_card = fitz.Rect(45, 378, W - 45, 465)
    page.draw_rect(q_card, color=BLUE_100, fill=BLUE_50, width=1.5, radius=0.08)
    page.insert_text(fitz.Point(65, 403), "TWO-WAY VOICE LOOP: CITIZENS TRACK STATUS BY SPEAKING", fontsize=10.5, fontname="hebo", color=BLUE_600)
    page.insert_text(fitz.Point(65, 426), 'Citizen asks aloud:   "Mera ticket NV-1001 ka status kya hai?"', fontsize=10.5, fontname="helv", color=SLATE_900)
    page.insert_text(fitz.Point(65, 447), 'NagarVani speaks back: "Aapka ticket NV-1001 abhi In Progress par hai. Electrical team KPHB Phase 3 par kaam kar rahi hai."', fontsize=10, fontname="hebo", color=EMERALD_600)

    draw_footer(page, "Zero-friction loop: Speak to report, listen for confirmation, speak anytime to track repair progress.")


def build_slide_4(doc):
    page = doc.new_page(width=W, height=H)
    draw_header(page, 4, "WORKING PROTOTYPE SCREENS", "Three Connected Views Built & Running on Port 8000",
                "Visual tour of the Citizen Voice Portal, Ward Officer Triage Console, and Municipal Analytics.")

    # 3 Mockup Screens
    panels = [
        ("1. Citizen Voice Portal", EMERALD_600, EMERALD_50,
         [
             ("Language Selector", "Hindi | Telugu | English"),
             ("Big Tap-to-Speak Mic", "Live Web Speech + Waveform"),
             ("Instant Ticket Card", "Ticket NV-1001 + Spoken TTS"),
             ("Voice Status Bar", "Mic lookup for NV-XXXX"),
         ]),
        ("2. Ward Triage Console", BLUE_600, BLUE_50,
         [
             ("Live Grievance Feed", "Auto-sorted by SLA urgency"),
             ("Dept & Status Filters", "Sanitation, Roads, Water, Elec"),
             ("Duplicate Upvote Badge", "+7 reports clustered cleanly"),
             ("One-Click Resolve", "Logs officer verification note"),
         ]),
        ("3. Municipal Analytics", AMBER_600, AMBER_50,
         [
             ("Total Voice Tickets", "100% voice-captured KPIs"),
             ("Resolution Rate %", "Verified field closures"),
             ("Critical <12h Alerts", "Open manholes & live wires"),
             ("Department Workload", "Active load per ward officer"),
         ]),
    ]

    pw = 276
    gap = 21
    for i, (ptitle, acc, bg_soft, items) in enumerate(panels):
        x0 = 45 + i * (pw + gap)
        frame = fitz.Rect(x0, 120, x0 + pw, 462)
        page.draw_rect(frame, color=SLATE_200, fill=WHITE, width=1.5, radius=0.06)

        # Fake browser top bar
        page.draw_rect(fitz.Rect(x0, 120, x0 + pw, 152), color=None, fill=bg_soft)
        for d in range(3):
            page.draw_circle(fitz.Point(x0 + 16 + d * 10, 136), 3, color=acc, fill=acc)
        page.insert_text(fitz.Point(x0 + 50, 140), ptitle, fontsize=11, fontname="hebo", color=acc)

        # Mini graphic inside each mockup
        if i == 0:
            page.draw_circle(fitz.Point(x0 + pw / 2, 195), 24, color=EMERALD_100, fill=EMERALD_50, width=1.5)
            page.draw_circle(fitz.Point(x0 + pw / 2, 195), 15, color=EMERALD_600, fill=EMERALD_600)
            page.insert_text(fitz.Point(x0 + pw / 2 - 8, 198), "MIC", fontsize=8, fontname="hebo", color=WHITE)
        elif i == 1:
            for r_idx, col in enumerate([ROSE_600, AMBER_600, EMERALD_600]):
                ry = 170 + r_idx * 17
                page.draw_rect(fitz.Rect(x0 + 20, ry, x0 + pw - 20, ry + 12), color=SLATE_200, fill=SLATE_100, radius=0.1)
                page.draw_rect(fitz.Rect(x0 + 22, ry + 2, x0 + 56, ry + 10), color=None, fill=col, radius=0.15)
        else:
            bars = [(45, BLUE_600), (75, EMERALD_600), (35, ROSE_600), (60, AMBER_600)]
            for b_idx, (bh, col) in enumerate(bars):
                bx = x0 + 48 + b_idx * 48
                page.draw_rect(fitz.Rect(bx, 222 - bh * 0.65, bx + 26, 222), color=None, fill=col, radius=0.08)

        # Feature rows below mockup graphic
        y = 240
        for h_txt, b_txt in items:
            row = fitz.Rect(x0 + 14, y, x0 + pw - 14, y + 46)
            page.draw_rect(row, color=SLATE_200, fill=SLATE_50 if False else BG_CANVAS, width=1, radius=0.1)
            page.insert_text(fitz.Point(x0 + 24, y + 18), h_txt, fontsize=10, fontname="hebo", color=SLATE_900)
            page.insert_text(fitz.Point(x0 + 24, y + 35), b_txt, fontsize=9, fontname="helv", color=SLATE_500)
            y += 53

    draw_footer(page, "Live end-to-end prototype: Citizen voice portal + Municipal ward triage + Real-time analytics.")


def build_slide_5(doc):
    page = doc.new_page(width=W, height=H)
    draw_header(page, 5, "TARGET USERS & MARKET", "Serving 700M+ Citizens & 4,500+ Urban Local Bodies",
                "Built for everyday Indians who notice civic hazards first, and municipal bodies mandated to fix them.")

    # Left: 3 User Personas
    personas = [
        ("Everyday Citizens & Seniors", "Homemakers, elderly citizens, and vernacular speakers",
         "Speak in Telugu or Hindi without navigating English apps or CAPTCHAs.", BLUE_50, BLUE_600),
        ("Daily Commuters & Gig Workers", "Auto drivers, delivery riders, street vendors",
         "Report potholes, dark streets & water leaks hands-free in 15 seconds.", EMERALD_50, EMERALD_600),
        ("Municipal Ward Officers & ULBs", "GHMC, Smart City ICCCs, 4,500+ ULBs, 250K Panchayats",
         "Receive geocoded, deduplicated, SLA-prioritized repair tickets.", AMBER_50, AMBER_600),
    ]
    y = 122
    for title, who, benefit, fill_c, acc_c in personas:
        card = fitz.Rect(45, y, 505, y + 104)
        page.draw_rect(card, color=SLATE_200, fill=WHITE, width=1.5, radius=0.06)
        page.draw_rect(fitz.Rect(45, y, 55, y + 104), color=None, fill=acc_c)
        page.draw_rect(fitz.Rect(68, y + 12, 275, y + 30), color=None, fill=fill_c, radius=0.15)
        page.insert_text(fitz.Point(75, y + 24), title, fontsize=10, fontname="hebo", color=acc_c)
        page.insert_text(fitz.Point(68, y + 50), who, fontsize=10.5, fontname="hebo", color=SLATE_900)
        page.insert_textbox(fitz.Rect(68, y + 60, 490, y + 98), benefit, fontsize=9.5, fontname="helv", color=SLATE_700, lineheight=1.3)
        y += 116

    # Right: Visual Market Funnel
    m_card = fitz.Rect(530, 122, W - 45, 458)
    page.draw_rect(m_card, color=SLATE_200, fill=WHITE, width=1.5, radius=0.06)
    page.insert_text(fitz.Point(550, 148), "ADDRESSABLE MARKET FUNNEL", fontsize=11, fontname="hebo", color=SLATE_900)

    funnel = [
        ("700M+ Vernacular Citizens", "Non-English mobile users across India", 345, BLUE_50, BLUE_600),
        ("250,000+ Gram Panchayats", "Rural local civic bodies needing voice access", 295, EMERALD_50, EMERALD_600),
        ("4,500+ Urban Local Bodies", "Municipalities & Smart City ICCCs (B2G)", 245, AMBER_50, AMBER_600),
        ("Rs. 12,000 Cr / Yr Spend", "Urban civic operations & call center budget", 195, PURPLE_50, PURPLE_600),
    ]
    cx = 722
    fy = 170
    for top_txt, sub_txt, fw, f_fill, f_acc in funnel:
        box = fitz.Rect(cx - fw / 2, fy, cx + fw / 2, fy + 58)
        page.draw_rect(box, color=f_acc, fill=f_fill, width=1.2, radius=0.12)
        page.insert_text(fitz.Point(cx - fw / 2 + 14, fy + 24), top_txt, fontsize=12, fontname="hebo", color=f_acc)
        page.insert_text(fitz.Point(cx - fw / 2 + 14, fy + 43), sub_txt, fontsize=8.8, fontname="helv", color=SLATE_700)
        fy += 70

    draw_footer(page, "Alignment: Directly supports Digital India, Smart Cities Mission (ICCC), and Bhashini vernacular access.")


def build_slide_6(doc):
    page = doc.new_page(width=W, height=H)
    draw_header(page, 6, "SYSTEM ARCHITECTURE", "Lightweight, Resilient & Zero-Key Ready Stack",
                "Modular FastAPI + Web Speech + Vernacular NLP architecture packaged for one-command Docker deployment.")

    layers = [
        ("LAYER 1: CITIZEN & OFFICER INTERFACE", BLUE_50, BLUE_600,
         ["Web Speech API (hi-IN / te-IN / en-IN)", "Live Audio Waveform & TTS Playback", "Tailwind Light-Theme Ward Console"]),
        ("LAYER 2: SPEECH & VERNACULAR NLP ENGINE", EMERALD_50, EMERALD_600,
         ["Wispr Flow ASR / Browser Speech Capture", "Telugu-Hindi-English Language Detector", "Department, Landmark & Severity Parser"]),
        ("LAYER 3: TRIAGE, CLUSTERING & SLA CORE", AMBER_50, AMBER_600,
         ["Spatial Proximity Deduplication (200m)", "Critical (12h) / High (24h) / Med (48h) SLA", "Spoken Ticket Query & Confirmation Gen"]),
        ("LAYER 4: DATA & ZERO-KEY INFRASTRUCTURE", PURPLE_50, PURPLE_600,
         ["SQLite (WAL Mode) / PostGIS Ready", "Docker + Docker Compose (Port 8000)", "100% Autonomous Local Fallback (No Keys)"]),
    ]

    ly = 122
    for title, fill_c, acc_c, cols in layers:
        l_rect = fitz.Rect(45, ly, W - 45, ly + 72)
        page.draw_rect(l_rect, color=acc_c, fill=WHITE, width=1.3, radius=0.08)
        page.draw_rect(fitz.Rect(45, ly, 290, ly + 72), color=None, fill=fill_c)
        page.insert_textbox(fitz.Rect(58, ly + 18, 280, ly + 62), title, fontsize=10.5, fontname="hebo", color=acc_c, lineheight=1.25)

        avail_w = (W - 45 - 14) - 304
        cw = (avail_w - 20) / 3
        for idx, ctxt in enumerate(cols):
            cx0 = 304 + idx * (cw + 10)
            pill = fitz.Rect(cx0, ly + 13, cx0 + cw, ly + 59)
            page.draw_rect(pill, color=SLATE_200, fill=BG_CANVAS, width=1, radius=0.1)
            page.insert_textbox(fitz.Rect(cx0 + 9, ly + 20, cx0 + cw - 9, ly + 55), ctxt, fontsize=9.2, fontname="hebo", color=SLATE_900, lineheight=1.25)

        if ly < 360:
            # Down arrow between layers
            ax = W / 2
            page.draw_line(fitz.Point(ax, ly + 72), fitz.Point(ax, ly + 86), color=SLATE_500, width=2)
            page.draw_polyline([fitz.Point(ax - 5, ly + 81), fitz.Point(ax, ly + 86), fitz.Point(ax + 5, ly + 81)], color=SLATE_500, width=2)
        ly += 88

    draw_footer(page, "Runs with `docker compose up` on any machine with zero external API keys; upgrades seamlessly if keys are added.")


def build_slide_7(doc):
    page = doc.new_page(width=W, height=H)
    draw_header(page, 7, "DEPENDENCIES, COSTS & RISK MITIGATION", "Sub-Rs. 0.15 Unit Economics & Resilient Fallbacks",
                "What NagarVani depends on, exact per-ticket cost breakdown, and how zero-key fallbacks eliminate single points of failure.")

    # Top: Visual Bar Chart Comparison
    chart_card = fitz.Rect(45, 118, W - 45, 245)
    page.draw_rect(chart_card, color=SLATE_200, fill=WHITE, width=1.5, radius=0.06)
    page.insert_text(fitz.Point(65, 142), "COST PER GRIEVANCE TICKET: HUMAN CALL CENTER vs. NAGARVANI VOICE AI", fontsize=10.5, fontname="hebo", color=SLATE_900)

    # Bar 1: Call Center
    page.insert_text(fitz.Point(65, 174), "Human Call Center Operator", fontsize=10, fontname="hebo", color=SLATE_700)
    page.draw_rect(fitz.Rect(255, 160, 795, 182), color=None, fill=ROSE_600, radius=0.15)
    page.insert_text(fitz.Point(808, 175), "Rs. 25 - 40 / call", fontsize=10.5, fontname="hebo", color=ROSE_600)

    # Bar 2: NagarVani
    page.insert_text(fitz.Point(65, 212), "NagarVani Voice Pipeline", fontsize=10, fontname="hebo", color=EMERALD_600)
    page.draw_rect(fitz.Rect(255, 198, 285, 220), color=None, fill=EMERALD_600, radius=0.15)
    page.insert_text(fitz.Point(298, 213), "Rs. 0.15 / ticket  (99.4% cost reduction | < 1.2s response)", fontsize=10.5, fontname="hebo", color=EMERALD_600)

    # Bottom: Dependency & Risk Table
    tbl = fitz.Rect(45, 260, W - 45, 468)
    page.draw_rect(tbl, color=SLATE_200, fill=WHITE, width=1.5, radius=0.06)
    page.draw_rect(fitz.Rect(45, 260, W - 45, 294), color=None, fill=SLATE_100)

    cols_x = [60, 260, 410, 625]
    headers = ["DEPENDENCY", "ESTIMATED COST", "AVAILABILITY RISK", "MITIGATION / FALLBACK"]
    for cx, htxt in zip(cols_x, headers):
        page.insert_text(fitz.Point(cx, 281), htxt, fontsize=9.5, fontname="hebo", color=SLATE_700)

    rows = [
        ("Speech ASR\n(Wispr Flow / Web Speech)", "Rs. 0.08 / 15s clip\n(Rs. 0 via Browser)", "Network drop or API outage\non street connections", "In-browser Web Speech API +\nlocal audio transcript fallback"),
        ("Entity & Dept NLP\n(Gemini Flash / Rules)", "Rs. 0.04 / parse\n(Rs. 0 local rules)", "LLM rate limits or missing\nAPI keys in deployment", "Deterministic phonetic NLP\nengine runs with ZERO keys"),
        ("Voice Reply TTS\n(SpeechSynthesis / Sarvam)", "Rs. 0.00 (Native TTS)\nRs. 0.03 (Neural)", "Robotic pronunciation on\nregional place names", "Native te-IN / hi-IN / en-IN\nvoice pack targeting"),
    ]
    ry = 304
    for dep, cost, risk, mit in rows:
        page.draw_line(fitz.Point(45, ry - 6), fitz.Point(W - 45, ry - 6), color=SLATE_200, width=1)
        page.insert_textbox(fitz.Rect(60, ry, 250, ry + 48), dep, fontsize=9.5, fontname="hebo", color=SLATE_900, lineheight=1.25)
        page.insert_textbox(fitz.Rect(260, ry, 400, ry + 48), cost, fontsize=9.5, fontname="helv", color=EMERALD_600, lineheight=1.25)
        page.insert_textbox(fitz.Rect(410, ry, 615, ry + 48), risk, fontsize=9.5, fontname="helv", color=SLATE_700, lineheight=1.25)
        page.insert_textbox(fitz.Rect(625, ry, W - 55, ry + 48), mit, fontsize=9.5, fontname="hebo", color=BLUE_600, lineheight=1.25)
        ry += 54

    draw_footer(page, "Zero-Key Guarantee: Every external cloud dependency has a built-in local fallback so civic service never stops.")


def build_slide_8(doc):
    page = doc.new_page(width=W, height=H)
    draw_header(page, 8, "LAUNCH PLAN & TEAM COMBATE", "Phased Rollout: Hyderabad Ward Pilot to Pan-India B2G SaaS",
                "Clear go-to-market plan starting with GHMC Ward 108, scaling via WhatsApp Voice Bot & municipal ICCCs.")

    # Horizontal Roadmap Line
    page.draw_line(fitz.Point(110, 145), fitz.Point(W - 110, 145), color=EMERALD_500, width=3)

    phases = [
        ("PHASE 1: MONTHS 1-3", "GHMC Ward Pilot", BLUE_50, BLUE_600,
         "Deploy in Ward 108 (Kukatpally) & Ward 112 (Madhapur). Launch WhatsApp Voice Bot + PWA for local RWAs & commuters."),
        ("PHASE 2: MONTHS 4-8", "Telangana Scale-Up", EMERALD_50, EMERALD_600,
         "Partner with Telangana MA&UD; integrate with 1913 civic helpline & Smart City ICCCs across 10 municipal corporations."),
        ("PHASE 3: MONTHS 9-18", "Pan-India B2G SaaS", AMBER_50, AMBER_600,
         "Expand to 100+ ULBs & MeeSeva/CSC rural voice kiosks. B2G SaaS license at Rs. 50,000 per municipal ward / year."),
    ]

    pw = 276
    gap = 21
    for i, (ptime, ptitle, fill_c, acc_c, pdesc) in enumerate(phases):
        x0 = 45 + i * (pw + gap)
        cx = x0 + pw / 2
        # Milestone node on line
        page.draw_circle(fitz.Point(cx, 145), 11, color=acc_c, fill=WHITE, width=3)
        page.draw_circle(fitz.Point(cx, 145), 5, color=acc_c, fill=acc_c)

        card = fitz.Rect(x0, 170, x0 + pw, 320)
        page.draw_rect(card, color=SLATE_200, fill=WHITE, width=1.5, radius=0.06)
        page.draw_rect(fitz.Rect(x0, 170, x0 + pw, 204), color=None, fill=fill_c)
        page.insert_text(fitz.Point(x0 + 16, 191), ptime, fontsize=9.5, fontname="hebo", color=acc_c)
        page.insert_text(fitz.Point(x0 + 16, 226), ptitle, fontsize=13.5, fontname="hebo", color=SLATE_900)
        page.insert_textbox(fitz.Rect(x0 + 16, 238, x0 + pw - 16, 310), pdesc, fontsize=9.8, fontname="helv", color=SLATE_700, lineheight=1.35)

    # Bottom Team Cards
    team = [
        ("ALLENKI SAI RAKESH  (Team Owner)", "B.Tech CSE  |  MLRITM, Hyderabad",
         "Full-Stack & AI/ML Engineer: Voice pipeline architecture, FastAPI backend, entity extraction & Dockerization.", BLUE_600),
        ("MITTA ARYAN RUPESH", "B.Tech CSE  |  MLRITM, Hyderabad",
         "Frontend & Systems Engineer: Voice-first UI/UX, Web Speech API integration, ward dashboard & testing.", EMERALD_600),
    ]
    tw = 425
    for i, (name, role, bio, acc) in enumerate(team):
        tx0 = 45 + i * (tw + 20)
        tcard = fitz.Rect(tx0, 342, tx0 + tw, 464)
        page.draw_rect(tcard, color=SLATE_200, fill=WHITE, width=1.5, radius=0.06)
        page.draw_rect(fitz.Rect(tx0, 342, tx0 + 8, 464), color=None, fill=acc)
        page.insert_text(fitz.Point(tx0 + 22, 370), name, fontsize=12, fontname="hebo", color=SLATE_900)
        page.insert_text(fitz.Point(tx0 + 22, 390), role, fontsize=10, fontname="hebo", color=acc)
        page.insert_textbox(fitz.Rect(tx0 + 22, 404, tx0 + tw - 16, 456), bio, fontsize=9.8, fontname="helv", color=SLATE_700, lineheight=1.35)

    draw_footer(page, "NagarVani: Public GitHub + 1-Command Docker + 7/7 Passing Tests + Light-Theme Voice Prototype Ready!")


def create_deck(pdf_path):
    doc = fitz.open()
    build_slide_1(doc)
    build_slide_2(doc)
    build_slide_3(doc)
    build_slide_4(doc)
    build_slide_5(doc)
    build_slide_6(doc)
    build_slide_7(doc)
    build_slide_8(doc)
    doc.save(pdf_path)
    doc.close()
    print(f"Created pictorial light-theme PDF: {pdf_path} (Size: {os.path.getsize(pdf_path) / 1024:.1f} KB)")


if __name__ == "__main__":
    create_deck(r"R:\Scaler X WFlow\NagarVani_Pitch_Deck.pdf")
