# Pilot Agreement — Intake Copilot

**Status:** Template. Counsel-review before sending the first signed copy. This is a working draft, not legal advice.

Replace `{{...}}` placeholders before sending. Keep this short — partners hate redlining 30-page MSAs for a 60-day pilot.

---

## Pilot Services Agreement

This Pilot Services Agreement (the "**Agreement**") is entered into as of {{Effective Date}} (the "**Effective Date**") by and between {{Provider Legal Name}} ("**Provider**") and {{Firm Legal Name}} ("**Firm**").

### 1. Pilot Services

Provider will provide its AI lead-intake software ("**Service**") to Firm for a 60-day evaluation period (the "**Pilot Term**"), beginning on the Effective Date.

The Service will, during the Pilot Term:
- Receive inbound leads from Firm's web form, SMS number, and any other channels mutually agreed in **Schedule A**.
- Apply qualification logic configured by Firm against incoming leads.
- Draft a proposed engagement packet for any lead that meets Firm's qualification criteria.
- Deliver qualified leads and drafted packets to Firm's designated case management system (per Schedule A).

### 2. Fees

Firm will pay Provider a flat fee of **$1,500 per month** during the Pilot Term, invoiced monthly in advance. No setup fee for pilots executed before {{Promo Cutoff Date}}.

Either party may terminate this Agreement on 7 days' written notice; Firm is responsible for fees pro-rated through the termination date.

### 3. Conversion to Standard Service

If Firm wishes to continue after the Pilot Term, the parties will execute Provider's standard Master Services Agreement at then-current standard pricing. Until and unless that MSA is executed, the Service automatically ends at the close of the Pilot Term.

### 4. Firm Responsibilities

Firm will:
- Provide Provider with qualification rules and case-acceptance criteria within 5 business days of the Effective Date.
- Designate a primary point of contact authorized to review and approve outbound communications.
- Review and approve all AI-generated outbound communications before send during the Pilot Term (no fully autonomous solicitation; consistent with applicable state bar rules).
- Provide reasonable access to its case management system for integration purposes.

### 5. Data, Confidentiality & Security

- Each party will treat the other's non-public information as confidential and use it only to perform under this Agreement.
- Lead data submitted to the Service is Firm's data. Provider will not use Firm's lead data to train any general-purpose model, will not share it with other customers, and will return or delete it within 30 days of termination.
- Provider will maintain reasonable administrative, physical, and technical safeguards consistent with industry standards for SaaS providers handling business-sensitive data.
- A standalone DPA / BAA may be executed if requested by Firm. Provider does not require PHI to operate the Service during the Pilot Term.

### 6. Intellectual Property

- Service, including software, models, prompts, and outputs not specific to Firm's data, is Provider's IP.
- Firm-specific qualification rules, lead data, and engagement-packet templates created by or for Firm remain Firm's IP.
- Provider may use anonymized, aggregated usage metrics (e.g., "average response time across pilots") for benchmarking and marketing, with no Firm-identifying detail.

### 7. Disclaimers & Liability

- The Service does not constitute legal advice. Firm is solely responsible for legal services it provides to its clients, including the qualification, acceptance, or rejection of any matter.
- Provider's aggregate liability under this Agreement is limited to the total fees paid by Firm under this Agreement in the 3 months preceding the claim.
- Each party disclaims indirect, consequential, special, and punitive damages.

### 8. Mutual Pilot Commitments (the soft asks — keep or drop based on firm)

Firm agrees, during the Pilot Term, to:
- Take a 30-minute weekly review call with Provider.
- Allow Provider to publicly name Firm as a pilot customer in marketing materials (deletion of this clause at Firm's request is acceptable).
- Provide a written testimonial or case-study quote if Pilot Term outcomes meet success criteria in Schedule A.

### 9. Miscellaneous

- Governing law: {{State}}.
- Notices: by email to the addresses below.
- Entire agreement: this Agreement plus Schedule A is the entire agreement and supersedes prior discussions.
- Counterparts and electronic signatures are valid.

---

**Provider:** {{Provider Legal Name}}
By: ____________________________ Name: __________ Title: __________ Date: __________

**Firm:** {{Firm Legal Name}}
By: ____________________________ Name: __________ Title: __________ Date: __________

---

## Schedule A — Pilot Setup

Fill in with the customer on the first onboarding call. Keep it tight.

- **Lead channels in scope:** [ ] Web form  [ ] SMS  [ ] Missed-call follow-up  [ ] Other: ___
- **Languages:** [ ] English only  [ ] English + Spanish
- **Practice areas in scope:** [ ] Auto  [ ] Slip & fall  [ ] Premises  [ ] Trucking  [ ] Med-mal  [ ] Other: ___
- **Jurisdiction(s):** ___
- **Qualification rules:** attached (Firm to provide within 5 business days)
- **CMS integration target:** [ ] Filevine  [ ] Litify  [ ] CASEpeer  [ ] Other: ___  [ ] None / email only
- **Primary point of contact (Firm):** Name __________ Email __________ Phone __________
- **Approval workflow for outbound:** [ ] Pre-send approval  [ ] Post-send audit only

### Pilot Success Criteria (the scoreboard — agreed up front)

The Pilot is considered successful at the 60-day mark if **at least two** of the following are true:
- Median time-from-lead-arrival to first qualified-lead delivery to Firm: < 5 minutes.
- Lead-to-qualified conversion rate measured during the Pilot is **≥** the firm's baseline rate.
- Firm's intake team reports time savings of ≥ 10 hours/week (self-reported on weekly review).
- ≥ 1 signed retainer attributed to a lead that arrived outside business hours during the Pilot.

If success criteria are met, Firm and Provider intend in good faith to negotiate a standard MSA at the rates listed on Provider's pricing page as of the conversion date.

---

## Negotiation playbook for the partner who pushes back

| They ask for | We give | We don't give |
|---|---|---|
| Lower price | Free first month, then $1.5k/mo for months 2–3 | Below $1k/mo. Below this, unit economics break. |
| 90-day pilot | Sure, same monthly fee | Free extension beyond 60 days |
| MSA before pilot starts | Offer to attach our standard MSA as Schedule B with rates blank until conversion | Skipping the pilot altogether for a half-priced annual |
| Custom DPA / BAA | Yes if they bring a reasonable starting draft | Bespoke from scratch in week 1 |
| Source-code escrow | Polite no — pre-revenue startup | n/a |
| SLA with uptime credits | 99.5% target, no $ credits during Pilot | Hard 99.9% with $ credits at this stage |
| MFN / Most Favored Nation | No | No |
| Exclusivity | No | No |
| Logo removal from marketing | Yes — strike clause 8 bullet 2 | n/a |
