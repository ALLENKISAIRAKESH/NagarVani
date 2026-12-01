# NagarVani — 3-Minute YouTube Demo Video Script

> **Hackathon:** Scaler × Wispr Flow "Build for Bharat" (Round 2)  
> **Team:** Combate  
> **Target Video Length:** 2 minutes 45 seconds (Strictly <= 3 minutes)  
> **Format:** Screen recording of `http://localhost:8000` with voiceover speaking live vernacular inputs.

---

### [0:00 – 0:30] Segment 1: The Hook & The Problem in Bharat
- **Visual:** Camera on speaker or screen showing typical English municipal grievance portal with 15 confusing form fields.
- **Voiceover:**
  > "Over 700 million citizens across Bharat face an invisible barrier in civic life. If a streetlight breaks in your lane, a drainage overflows, or a dangerous road pothole opens up, municipal portals force you through 15-field English forms, dropdowns, and captchas. As a result, 95% of issues go unreported. 
  > Speaking is the natural medium of India. We built **NagarVani** — a voice-first civic infrastructure platform that turns everyday spoken words into official, SLA-tracked municipal action in under 20 seconds, with zero typing and zero English required."

---

### [0:30 – 1:20] Segment 2: Live Core Voice Flow (Vernacular Reporting)
- **Visual:** Switch to browser showing NagarVani dashboard on `http://localhost:8000`. Show the green glowing microphone.
- **Screen Action:** Click the **Tap to Speak** button or click the Telugu sample.
- **Spoken Input (Telugu / Code-switching):**
  > *"Kukatpally KPHB Phase 3 lo main road meeda streetlight rendu rojula nunchi velagadam ledu, raatrelu chala cheekatiga undi, accident ayye chance undi."*
- **Visual Result on Screen:**
  - Real-time speech transcription appears in the transcript window.
  - User clicks "Register Voice Grievance".
  - The system instantly extracts:
    - **Department:** `Electrical & Street Lighting`
    - **Landmark:** `Kukatpally KPHB Phase 3`
    - **Severity:** `High` (accident hazard)
    - **SLA Clock:** `24 Hours`
    - **Generated Ticket ID:** `NV-1001`
  - Audio speaks back in natural Telugu:
    > *"Mee shikayatu darj cheyabadindi. Ticket number: NV-1001. Department: Electrical & Street Lighting. 24 gantallo pariskaristamu. Dhanyavaadamu."*
- **Voiceover:**
  > "Notice how with just one voice command, the citizen didn't have to select a department, find a ward code, or type a single letter. Our vernacular voice engine extracted the landmark, classified the hazard, and committed an official municipal SLA."

---

### [1:20 – 1:55] Segment 3: Multi-Language & Duplicate Clustering Demo
- **Screen Action:** Click Hindi sample button:
  > *"Miyapur X Roads ke paas drain overflow ho raha hai aur smell aa rahi hai bohot ganda, sadak par ganda paani beh raha hai."*
- **Visual Result:**
  - System registers grievance under `Sanitation & Solid Waste Management`.
  - Severity auto-classified as `Critical` with a **12-hour SLA**.
  - Speaks audio confirmation back in Hindi.
- **Voiceover:**
  > "NagarVani seamlessly understands Telugu, Hindi, Hinglish, and Indian English. Furthermore, if multiple neighbors report the same overflowing drain or pothole within 200 meters, our spatial clustering engine merges the reports, upvotes community urgency, and prevents duplicate contractor work orders."

---

### [1:55 – 2:25] Segment 4: Voice Status Tracking & Ward Officer Triage Console
- **Screen Action 1 (Voice Status Query):**
  - Type or speak into the Status tracker: *"Mera ticket NV-1001 ka status kya hai?"*
  - System immediately speaks back live status: *"Status update for Ticket NV-1001: Currently In Progress by Electrical Department team at Kukatpally KPHB Phase 3."*
- **Screen Action 2 (Ward Officer View):**
  - Click the **Ward Triage Console** tab.
  - Show the live feed of tickets, department filters, SLA countdown timers, and upvote counters.
  - Demonstrate clicking **"Resolve"** on a ticket and entering field verification notes.
- **Voiceover:**
  > "Citizens can ask for status updates anytime by speaking their ticket number. On the other side, Ward Officers receive a real-time, geocoded triage feed with SLA countdown timers, ensuring strict accountability."

---

### [2:25 – 2:45] Segment 5: Architecture, Unit Economics & Wrap-up
- **Visual:** Show Docker terminal (`docker compose up` running smoothly) and analytics tab.
- **Voiceover:**
  > "NagarVani runs entirely with a single command — `docker compose up` — requiring zero external secret keys to boot. At less than 15 paise per report, it reduces municipal grievance handling costs by 99% compared to traditional call centers.
  > Built for Bharat by Team Combate. Thank you!"
