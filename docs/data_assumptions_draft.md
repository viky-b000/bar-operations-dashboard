# Synthetic Data Assumptions — Draft to Correct

Status: DRAFT prepared Dec 10, 2026. viky_b approved synthetic POS data.
Next step: viky_b corrects these from real airport-bar experience before any data is generated. The point is that the assumptions come from domain knowledge, not guesses.

## Proposed scope
- Venue: high-volume airport bar/restaurant, open roughly 5:00 AM – 11:00 PM
- Period: 90 consecutive days
- Volume: roughly 150–350 transactions/day depending on day of week
- Roles: bartender, server (employee IDs only, no real names)
- Payment: mostly card, some cash

## Proposed patterns (confirm or fix)
- Peaks: late morning, mid-afternoon, and early evening flight banks; quieter mid-morning and late evening
- Week shape: Thu/Fri/Sun heavier travel days; Tue/Wed lighter (confirm)
- Guests per check: mostly 1–2, occasionally 3–4+
- Menu mix: beer and cocktails lead alcohol; burgers/wings/sandwiches lead food; coffee/breakfast early
- Prices: beer ~$9–12, cocktails ~$14–18, wine ~$13–16, entrees ~$16–24, coffee ~$4–5 (airport pricing — confirm)
- Tips: mostly 15–22% of subtotal on card; cash tips sometimes unrecorded/zero in POS (a realistic data-quality issue to document)
- Data-quality issues to include deliberately, in small amounts: a few null tips, a few refunds/voids, occasional duplicate rows — so cleaning steps in SQL are real

## Questions for viky_b (Session 1)
1. What are your actual shift times and dayparts?
2. Which hours are truly slammed vs. dead?
3. Typical check size for a solo traveler vs. a group?
4. Top 5 items you'd expect to sell most?
5. Anything airport-specific: flight-delay surges, early-morning alcohol rules, to-go orders?
