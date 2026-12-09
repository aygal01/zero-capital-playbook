#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

A solo developer with $0 upfront capital uses an AI coding assistant
to earn a first $500 within 72 hours, paid on completion.

Run: python3 main.py
Output is fully deterministic: same text on every run, no network,
no randomness, no files read or written.
"""

PLAYBOOK = """THE 72-HOUR ZERO-CAPITAL $500 PLAYBOOK
===========================================
Goal: $500 in your account within 72 hours. Starting capital: $0.
Tool: an AI coding assistant (free tier) + your laptop.
Rule: every dollar is tied to a named buyer, a named pain, a named
deliverable, a fixed price, and a word-for-word script. No audience
building, no blogging, no learning, no job applications.

THE THREE GIGS (prices sum to exactly $500)
--------------------------------------------
Gig 1 — $150: One-page booking landing page for a local dental clinic.
Gig 2 — $200: Shopify store polish for an Etsy seller moving to Shopify.
Gig 3 — $150: Listing-to-social automation for a real-estate agent.
Total: $150 + $200 + $150 = $500.

HOUR-BY-HOUR MAP
----------------
Hour  0-4   Set up profiles, payment rails, 2 portfolio pieces
Hour  4-6   Email 10 dental clinics / med spas (Gig 1 outreach)
Hour  6-12  Build Gig 1 with the AI assistant
Hour 12-16  Apply to 15 Shopify jobs on Upwork (Gig 2 outreach)
Hour 16-36  Build Gig 2, deliver, milestone released
Hour 36-40  Post in r/realtors, email 10 agents (Gig 3 outreach)
Hour 40-56  Build Gig 3 with the AI assistant
Hour 56-60  Deliver Gig 3, collect final $75
Hour 60-72  Collect all payments, gather testimonials, run fallbacks

BACKUP BUYERS (if a gig falls through, use these in the same hour)
------------------------------------------------------------------
- Chiropractors, physiotherapists, and salons: same booking-page
  pitch as Gig 1, same $150, same email — swap "dental clinic" for
  their business type and "patients" for "clients".
- WooCommerce / WordPress shop owners on Upwork ("WordPress speed
  fix", "WooCommerce store polish"): same $200 fixed-price pitch.
- Mortgage brokers and insurance agents: they also retype listings
  into social posts — same $150 automation pitch as Gig 3.
Never start a backup gig without its 50% upfront payment in hand.

HOUR 0-4 — SET UP (Friday 9:00 AM, Hour 0)
---------------------------------------------
1. Create free accounts: Upwork (upwork.com), Contra (contra.com),
   Fiverr (fiverr.com). Use the same name, photo, and headline on all
   three: "I ship your landing page / store fix in 24 hours — pay only
   when it is live."
2. Set up free payment rails now, before you need them:
   - PayPal (paypal.com) — send invoices, no monthly fee.
   - Stripe Payment Links (stripe.com, free account) — one link per gig.
3. Build TWO portfolio pieces with your AI assistant (2 hours, free):
   - A one-page booking landing page for a fictional dental clinic
     ("BrightSmile Dental — Book in 30 seconds"), with a working
     booking form that emails the owner.
   - A polished Shopify-style product page for a fictional candle shop
     ("Ember & Oak Candles"), with trust badges, reviews, and a
     working cart drawer.
   Host both free on GitHub Pages. These are your proof of work.

HOUR 4-12 — GIG 1: THE DENTAL CLINIC ($150)
----------------------------------------------
Buyer: a local dental clinic or med spa within 20 miles of you.
Pain: their website is a slow 6-page brochure with no online booking;
new patients call, get voicemail, and book with the competitor.
Where to find them: Google Maps, search "dentist near me" and
"med spa near me". Pick clinics whose site has no "Book online"
button. You need 10 names, phone numbers, and owner emails.
Deliverable: a one-page landing page (headline, services, prices,
Google reviews, booking form that emails the clinic) delivered as a
live link in 24 hours, plus a 5-minute Loom video showing how to edit
the phone number and hours.
Price: $150 flat, 50% ($75) upfront via PayPal invoice, 50% on delivery.
Outreach — send this exact cold email to all 10 clinics (Hour 4-6):

Subject: Your patients can't book online — I can fix that in 24 hours

Hi [Owner name],

I found [Clinic name] on Google Maps. Your site has no online booking
button, so patients who search at night call, reach voicemail, and
book with the clinic down the road instead.

I will build you a one-page booking page — your services, prices,
reviews, and a booking form that emails you instantly — live within
24 hours. Here is one I built: [your GitHub Pages link].

Price: $150 flat. $75 to start, $75 when it is live. If it is not live
in 24 hours, you pay nothing.

Can I build it for you today? Reply "yes" and I will start now.

[Your name] — [phone number]

Close: the first clinic that replies "yes" gets the gig. Send the
PayPal invoice the minute they say yes. Build with the AI assistant
in Hours 6-12 (reuse your portfolio page, swap in their name, photos,
services, and prices). Deliver the live link + Loom video at Hour 24.

HOUR 12-36 — GIG 2: THE SHOPIFY STORE POLISH ($200)
-----------------------------------------------------
Buyer: an Etsy seller with 200+ sales who just opened a Shopify store
(or says "link in bio" to a bare Shopify store).
Pain: their Shopify store looks like the default theme — no trust
badges, no reviews, blurry product photos, checkout that drops buyers.
They are losing the sale Etsy used to hand them.
Where to find them: Upwork — search jobs for "Shopify store setup",
"Shopify theme customization", "Shopify store polish". Also Fiverr
buyer requests and Contra. Apply to 15 jobs in Hour 12-16.
Deliverable: theme polish (trust badges, review section, shipping /
returns page, announcement bar, checkout button fixes), 5 product
pages cleaned up, mobile checked. Delivered as a live store link in
24 hours, with a 5-minute Loom walkthrough.
Price: $200 flat, paid through Upwork escrow (milestone: $200, released
on delivery) or 50/50 via PayPal invoice if off-platform.
Outreach — send this exact Upwork proposal to every matching job:

Hi — I will polish your Shopify store in 24 hours, flat $200.

Your store looks like the default theme, so buyers do not trust it
yet. I will add trust badges, a reviews section, a shipping/returns
page, fix your checkout buttons, and clean up 5 product pages — and
check it all on mobile.

Here is a store page I built: [your GitHub Pages link].

I work on a fixed price with a 24-hour deadline: if it is not live
in 24 hours, you pay nothing. Tell me your store URL and I will
start today.

[Your name]

Close: accept the first $200 escrow milestone. Build in Hours 16-36
with the AI assistant (reuse your candle-shop portfolio piece as the
template). Deliver live link + Loom at Hour 36, then ask for the
milestone release in the same message.

HOUR 36-60 — GIG 3: THE REAL-ESTATE AUTOMATION ($150)
--------------------------------------------------------
Buyer: a solo real-estate agent or small brokerage (2-10 agents) who
posts listings on Instagram and Facebook by hand.
Pain: every new listing means 20 minutes of retyping the address,
price, beds/baths, and photos into a social post — 3 listings a week
is an hour of copy-paste they hate.
Where to find them: Reddit r/realtors and r/RealEstate (post the
script below), and cold email to agents on Zillow/Redfin whose
listings have no social links.
Deliverable: a one-click script + 10-minute setup that turns a listing
(a pasted address, price, beds, baths, and photo folder) into a
ready-to-post Instagram/Facebook caption and image set, plus a
one-page setup guide. Delivered as a zip + Loom video.
Price: $150 flat, 50% upfront via Stripe Payment Link, 50% on delivery.
Outreach — post this exact text in r/realtors (Hour 36) and email it
to 10 agents:

Title: I will automate your listing posts — $150, done in 24 hours

I build a small tool for solo agents: paste a listing's address,
price, beds/baths, and photos, and it writes your Instagram/Facebook
caption and formats your images — no more retyping every listing.

$150 flat, half to start, half when it works on your next listing.
Done in 24 hours or you pay nothing. Comment or DM me your next
listing and I will start today.

Close: first agent who pays the $75 Stripe link gets the gig. Build
in Hours 40-56 with the AI assistant (a small Python script + a
caption template). Deliver the zip + Loom at Hour 60, collect the
final $75.

HOUR 60-72 — COLLECT, PROVE, REPEAT
--------------------------------------
1. Collect every final payment the hour it is delivered. Do not start
   the next gig until the previous invoice is paid.
2. Ask each buyer for one sentence of feedback + permission to show
   the work. Add all three to your Upwork/Contra profiles.
3. If any gig fell through, run the fallback in the same hour:
   - Post the Gig 1 email as a Fiverr gig ("I will build your booking
     landing page in 24 hours — $150").
   - Post the Gig 3 script in r/forhire with the title above.
   - Email 10 more clinics from your Google Maps list.
4. Hour 72 total: $150 + $200 + $150 = $500, all paid on completion.

WHY THIS WORKS (AND WHY GENERIC ADVICE DOES NOT)
--------------------------------------------------
- Every buyer already has the pain and the money; you are not
  convincing anyone to want something new.
- Every price is fixed and small enough to approve in one reply.
- "Pay nothing if it is not live in 24 hours" removes the buyer's
  risk, which is the only reason a stranger says yes fast.
- The AI assistant does the building; your job is finding buyers,
  sending the scripts, and collecting payment.
- 40 outreach messages (10 clinics + 15 Upwork jobs + 10 agents +
  5 extras) at a conservative 10% reply rate = 4 buyers for 3 gigs.

THE MATH
--------
Gig 1 — dental booking page:            $150
Gig 2 — Shopify store polish:           $200
Gig 3 — listing-post automation:         $150
                                        -----
TOTAL EARNED IN 72 HOURS:                $500
Upfront capital required:                  $0
"""


def main():
    print(PLAYBOOK, end="")


if __name__ == "__main__":
    main()
