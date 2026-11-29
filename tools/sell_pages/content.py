# -*- coding: utf-8 -*-
"""Page data for the "sell to us" pages on ProNetGear.com.

Only model names verified against vendor pages (or series-level names that are
well established) are listed. Nothing here promises price, payment timing or pickup.
"""

DATE = "2026-11-29"

# ----------------------------------------------------------------- shared text
SOURCING = (
    "<strong>Legitimate sourcing only.</strong> We buy equipment that you can show was "
    "bought through proper channels. Be ready to share the purchase invoice or other proof "
    "of ownership, plus serial numbers. We cannot buy stolen, lost or counterfeit units, "
    "equipment still under lease or finance, gear owned by an ISP or carrier, or devices "
    "that are still locked to another organisation's cloud account."
)

SEND_COMMON = [
    "Brand, exact model and part number, as printed on the label",
    "Quantity, and whether the units are boxed or loose",
    "Serial numbers or clear photos of the labels",
    "Condition: still in service, recently removed, or stored; and whether you have tested them",
    "What is included: power adapters, PoE injectors, mounting kits, cables, original boxes",
    "Purchase invoice, or other proof of ownership, and roughly how old the units are",
    "Your city, so we can discuss how to inspect and collect the lot",
]

FACTORS_COMMON = [
    "Exact model and how current it is: newer generations usually hold value better",
    "Quantity: a complete lot of one model is easier to move than a mixed handful",
    "Working condition, physical condition and what is included in the box",
    "Region or SKU variant, and whether the unit can be used in India",
    "Licence, firmware and account state, where the model depends on them",
    "Whether the invoice and serial numbers can be shown",
]

STEPS = [
    ("Send us the details",
     "Message us the model, quantity, photos and invoice details on WhatsApp, or email them. A spreadsheet or a photo of the stock list is fine."),
    ("Get our offer",
     "We review the details and reply with whether we can buy and a proposed price for the lot. If something is unclear we will ask before quoting."),
    ("Verify and complete",
     "We check that the units match the description and that ownership is clear. When both are in order, we complete the purchase with you."),
]

DISCLAIMER = (
    "Brand and product names on this page are trademarks of their respective owners. ProNetGear is an "
    "independent reseller and is not affiliated with or endorsed by any of them. Models are named only to "
    "describe the equipment we buy, and the lists are examples, not a complete catalogue."
)

AUDIENCE = (
    "We are mainly interested in surplus quantities from businesses, system integrators, "
    "event companies, offices, campuses and ISPs. If you have a single high-value unit, message us "
    "and we will tell you whether we can take it."
)

# ----------------------------------------------------------------- pages
PAGES = []

def P(**kw):
    PAGES.append(kw)

# ---------------------------------------------------------------- HUB
P(
 slug="sell-used-networking-equipment",
 label="Sell to us",
 title="Sell Used Networking Equipment in India | ProNetGear",
 desc="Have surplus Wi-Fi access points, controllers, PoE switches, firewalls or routers in working condition? Sell them to ProNetGear, Delhi NCR.",
 kw="sell used networking equipment India, sell surplus network equipment, liquidate networking gear, sell used access points, sell used switches, sell used routers firewalls, networking equipment buyer Delhi",
 h1="Sell your surplus networking equipment to ProNetGear",
 lead="We buy working enterprise Wi-Fi access points, WLAN controllers, PoE and 10G/40G switches, firewalls and routers when you have surplus quantity to liquidate. Based in Delhi NCR.",
 wa="Hi, I would like to sell surplus networking equipment. Model: ___ Quantity: ___ Condition: ___",
 hub=True,
 intro=[
  "If your company, campus, event business or network project has working networking equipment sitting unused, ProNetGear can buy it. We resell used and surplus gear from our own event deployments, so we know what is worth buying and how to describe it honestly to the next owner.",
  AUDIENCE,
 ],
 sections=[
  ("What we buy",
   "<p>We buy working equipment in the categories below. Each category has its own page with the models we look for and what to send us.</p>"),
 ],
 hub_groups=[
  ("Wi-Fi and wireless controllers", [
    ("ap","sell-used-ruckus-access-points","Ruckus access points","Wi-Fi 5, 6, 6E and 7 Ruckus indoor and outdoor APs."),
    ("ap","sell-used-wifi-access-points","Other-brand access points","Cisco, Aruba, UniFi, Omada, Juniper Mist and more."),
    ("ap","sell-used-wifi-6-access-points","Wi-Fi 6 access points","802.11ax APs from enterprise and prosumer vendors."),
    ("ap","sell-used-wifi-6e-access-points","Wi-Fi 6E access points","Tri-band APs with 6 GHz support."),
    ("ap","sell-used-wifi-7-access-points","Wi-Fi 7 access points","802.11be APs, including nearly new surplus."),
    ("device","sell-used-wlan-controllers","WLAN controllers","ZoneDirector, SmartZone, Cisco, Aruba and Omada controllers."),
  ]),
  ("Switches, firewalls and routers", [
    ("poe","sell-used-poe-switches","Gigabit PoE switches","PoE, PoE+ and PoE++ managed switches."),
    ("switch","sell-used-10g-switches","10G switches","SFP+ and 10GBASE-T access, aggregation and core."),
    ("sfp","sell-used-40g-switches","40G switches","QSFP+ switches and 40G uplink models."),
    ("device","sell-used-firewalls","Firewalls","FortiGate, Palo Alto, Cisco, Sophos, SonicWall and more."),
    ("router","sell-used-routers","Routers","Cisco ISR, MikroTik, EdgeRouter, Juniper and more."),
  ]),
 ],
 factors=FACTORS_COMMON,
 send=SEND_COMMON,
 faq=[
  ("What kind of networking equipment do you buy?",
   "We buy working enterprise and business-grade Wi-Fi access points, WLAN controllers, managed PoE switches, 10G and 40G switches, firewalls and routers. Each type has its own page listing the models we look for."),
  ("Do you buy equipment that is not working?",
   "We are looking for equipment in working condition. If a unit is faulty or untested, tell us at the start and we will say whether it is something we can consider."),
  ("Can I sell just one or two units?",
   "We are mainly interested in surplus quantities. If you have a single high-value unit, message us with the model and photos and we will tell you whether we can take it."),
  ("What proof of ownership do you need?",
   "A purchase invoice or other proof of ownership, plus serial numbers. We buy only legitimately sourced equipment, and we cannot buy stolen, lost, counterfeit or lease-owned gear."),
  ("Which cities do you buy from?",
   "We are based in Delhi NCR. Tell us your city and the size of the lot, and we will discuss how to inspect and collect it."),
  ("How do I get an offer?",
   "Send the brand, model, quantity, photos and invoice details on WhatsApp or email. We review them and reply with whether we can buy and a proposed price for the lot."),
 ],
 related=[
  ("Looking to buy instead? Our <a href=/inventory>used inventory</a> lists what we currently have for sale, and the <a href=/used-wifi-access-points-buying-guide>Wi-Fi buying guide</a> explains what we check before listing enterprise access points.",),
 ],
 related_slugs=[],
)

# ---------------------------------------------------------------- RUCKUS
P(
 slug="sell-used-ruckus-access-points",
 label="Ruckus access points",
 title="Sell Used Ruckus Access Points in India | ProNetGear",
 desc="Sell surplus Ruckus access points, from ZoneFlex and R-series to Wi-Fi 6, 6E and 7 models such as R650, R760 and R770. Delhi NCR buyer.",
 kw="sell used Ruckus access points, sell Ruckus AP India, Ruckus R650 sell, Ruckus R750 resale, Ruckus ZoneFlex buyer, Ruckus T350 outdoor sell, surplus Ruckus Wi-Fi",
 h1="Sell your used Ruckus access points",
 lead="Ruckus indoor, outdoor and wall-plate access points in working condition, from older ZoneFlex units to current Wi-Fi 6, 6E and 7 models. Surplus lots welcome.",
 wa="Hi, I would like to sell Ruckus access points. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "Ruckus access points are common in hotels, campuses, hospitals, stadiums and event networks, and they stay in demand on the second-hand market. If a deployment has been refreshed or a project has ended and you are left with working units, we can make an offer for the whole lot.",
  "We also run Ruckus gear ourselves: our event stock includes outdoor T-series and ZoneFlex units, so we are comfortable with how these access points are managed, reset and redeployed.",
 ],
 models=[
  ("Wi-Fi 7", "R370, R575, R670, R770 (indoor); H670 (wall plate); T670 and T670sn (outdoor)", "Current generation. Newer units can be worth more if complete."),
  ("Wi-Fi 6E", "R560, R760", "Tri-band with 6 GHz. Region SKU matters."),
  ("Wi-Fi 6", "R350 and R350e, R550, R650, R750, R850; T350 series (T350d, T350se, T350c) and T750 outdoor; H350 and H550 wall plate", "The most common Ruckus surplus we see asked about."),
  ("Wi-Fi 5 and older", "R310, R320, R510, R610, R710, R720, R730; T310, T610, T710; ZoneFlex 7982, 7372, 7352, 7782; T300 series (T301n, T301s)", "Older models: we look at quantity and condition."),
 ],
 sections=[
  ("Ruckus-specific things that affect your offer",
   "<p>Ruckus access points can be managed by a ZoneDirector or SmartZone controller, or run Unleashed firmware, depending on the model and firmware. When you write to us, tell us how the units were managed and what firmware they were last running.</p>"
   "<p>Many Ruckus part numbers carry a region suffix, for example <em>-US00</em> or <em>-WW00</em>. The suffix tells us which regulatory variant the unit is, and it matters for how the unit can be used in India. Please include the full part number from the label, not only the model name.</p>"
   "<p>Units that were registered to a Ruckus cloud or support account should be removed from it before sale, where the platform allows it. If you are not sure how, ask us before you start; we can tell you what to check.</p>"),
 ],
 factors=[
  "Model and generation: Wi-Fi 6, 6E and 7 units generally attract more interest than ZoneFlex-era units",
  "Full part number including the region suffix",
  "Quantity and whether the lot includes power adapters or PoE injectors and mounting brackets",
  "Whether the units were controller-managed, ran Unleashed, or were last reset",
  "Physical condition: cracked housings, damaged ports or missing brackets lower the offer",
  "Invoice and serial numbers for the lot",
 ],
 send=SEND_COMMON,
 faq=[
  ("Which Ruckus access points do you buy?",
   "We look at Ruckus access points across generations: Wi-Fi 7 models such as R770 and R670, Wi-Fi 6E R760 and R560, Wi-Fi 6 models such as R650, R750 and T350 series, and older ZoneFlex and R-series units. Message us the exact part number and we will confirm."),
  ("Do I need to remove the access points from my ZoneDirector or SmartZone first?",
   "Please tell us how the units were managed. Where possible, remove them from the controller and reset them to factory defaults before sale, so the next owner can set them up cleanly. If you are not sure, ask us before you start."),
  ("Does the region suffix on a Ruckus part number matter?",
   "Yes. Ruckus part numbers carry region suffixes such as US00 or WW00 that identify the regulatory variant. Include the full part number from the label so we can assess whether the unit suits use in India."),
  ("Can I sell a mixed lot of old and new Ruckus models?",
   "Yes, send us the full list with quantities. We may price each model separately, since newer generations and older ZoneFlex units are valued differently."),
  ("Do you buy Ruckus controllers too?",
   "Yes, we look at ZoneDirector and SmartZone appliances. See our WLAN controllers page for the models and what affects their value."),
 ],
 related=[
  ("If your Ruckus lot is on the newer side, the pages on <a href=/sell-used-wifi-6-access-points>Wi-Fi 6</a>, <a href=/sell-used-wifi-6e-access-points>Wi-Fi 6E</a> and <a href=/sell-used-wifi-7-access-points>Wi-Fi 7</a> access points cover each generation across all brands.",),
  ("Selling the controller along with the access points? Read about <a href=/sell-used-wlan-controllers>selling WLAN controllers</a>, and see the Ruckus gear we currently stock in our <a href=/wifi-access-points>Wi-Fi access points category</a>.",),
 ],
)

# ---------------------------------------------------------------- OTHER BRANDS
P(
 slug="sell-used-wifi-access-points",
 label="Wi-Fi access points (other brands)",
 title="Sell Used Wi-Fi Access Points in India | ProNetGear",
 desc="Sell surplus enterprise Wi-Fi access points: Cisco, Meraki, Aruba, UniFi, Omada, Juniper Mist and more. Working units, legit sourcing. Delhi NCR.",
 kw="sell used Wi-Fi access points, sell Cisco access points India, sell Aruba access points, sell UniFi access points, sell Meraki AP, sell enterprise wireless access points, liquidate access points",
 h1="Sell used Wi-Fi access points: Cisco, Aruba, UniFi, Omada and more",
 lead="Surplus enterprise access points from the major brands, in working condition. We buy lots, and we take older Wi-Fi 5 units as well as current generations.",
 wa="Hi, I would like to sell Wi-Fi access points. Brand and model: ___ Quantity: ___ Condition: ___",
 intro=[
  "Enterprise access points are usually bought in quantity and retired in quantity: an office refit, a campus refresh, a finished event or a cancelled rollout leaves a pallet of working units. This page covers the major non-Ruckus brands. For Ruckus, see our <a href=/sell-used-ruckus-access-points>Ruckus access points page</a>.",
  "Looking for a specific generation? Wi-Fi 6, 6E and 7 units have their own pages, linked below.",
 ],
 models=[
  ("Cisco and Cisco Meraki", "Catalyst 9105AX, 9115AX, 9120AX, 9130AX; Catalyst 9136I, 9162I, 9164I, 9166I; CW9172I, CW9174I, CW9176I, CW9178I; Aironet series", "Cloud-managed (Meraki) units must be unclaimed by the current owner first."),
  ("Aruba (HPE)", "500 Series (AP-505, AP-515 and others); 610, 630 and 650 Series (AP-615, AP-635, AP-655); 730 Series (AP-734, AP-735)", "Check controller or Aruba Central dependence."),
  ("Ubiquiti UniFi", "U6+, U6 Lite, U6 Long-Range, U6 Pro, U6 Mesh, U6 In-Wall, U6 Enterprise; U7 Lite, U7 Pro, U7 Pro Max, U7 Pro XG, U7 Outdoor; older UAP-AC models", "Release from your UniFi controller before sale."),
  ("TP-Link Omada", "EAP610, EAP613, EAP620 HD, EAP650, EAP660 HD, EAP670, EAP690E HD; EAP720, EAP770, EAP773, EAP783", "Omada hardware is easy to reset and redeploy."),
  ("Juniper Mist", "AP12, AP32, AP33, AP43, AP63; AP24, AP34, AP45, AP64; AP36, AP47, AP66", "Cloud-claimed units must be released by the owner."),
  ("Other brands", "Business-grade access points from other well-known vendors", "Ask us. Send the model and photos."),
 ],
 sections=[
  ("Cloud-managed access points: release them first",
   "<p>Many current access points, including Cisco Meraki, Juniper Mist and Aruba Central deployments, are tied to a cloud account. A device that is still claimed by your organisation cannot simply be claimed by the next owner. For Meraki, a device already claimed in another organisation cannot be claimed elsewhere until the owner removes it from its network and unclaims it, and Meraki support will not do this on the owner's behalf.</p>"
   "<p>Licences usually do not travel with the hardware either, so the next owner may need to buy new ones. Tell us whether your units are cloud-managed and whether they have been released; this is one of the biggest factors in whether we can make an offer.</p>"),
  ("Older Wi-Fi 5 units",
   "<p>We also consider older 802.11ac access points when they come as a larger lot in good working condition. They are valued far below current-generation units, so quantity and condition matter more than the badge.</p>"),
 ],
 factors=[
  "Brand and exact model: premium enterprise lines hold value better than entry-level units",
  "Whether the units are cloud-managed and have been released from the account",
  "Remaining licences or subscriptions, and whether they are transferable",
  "Quantity, and how many of each model are in the lot",
  "Physical condition, and whether mounting brackets and injectors are included",
  "Invoice and serial numbers",
 ],
 send=SEND_COMMON + ["Whether the units are controller-managed or cloud-managed, and their release status"],
 faq=[
  ("Which brands of access points do you buy?",
   "We look at enterprise and business-grade access points from Cisco and Meraki, Aruba, Ubiquiti UniFi, TP-Link Omada, Juniper Mist and others, as well as Ruckus. Send the model and quantity and we will confirm."),
  ("Do cloud-managed access points need to be released before I sell?",
   "Yes. Cloud-managed units such as Meraki or Mist devices must be removed from your organisation or account before sale. A Meraki device claimed in another organisation cannot be claimed elsewhere until its owner unclaims it."),
  ("Do licences transfer with the access point?",
   "Often they do not. Cloud licences and subscriptions are usually tied to the original customer, so the next owner may need to buy new ones. Tell us what licences exist and what state they are in."),
  ("Do you buy old Wi-Fi 5 access points?",
   "We consider them as lots in working condition, but they are valued well below Wi-Fi 6, 6E and 7 units. Quantity and condition matter more."),
  ("Do you buy outdoor and wall-plate access points?",
   "Yes, working outdoor, wall-plate and ceiling-mount access points are all fine. Include the mounting hardware and any PoE injectors with the lot."),
  ("Can I sell access points still in their original boxes?",
   "Yes, and sealed or boxed units are easy for us to assess. Tell us if the boxes were opened and send photos of the labels."),
 ],
 related=[
  ("Our dedicated pages cover each generation across brands: <a href=/sell-used-wifi-6-access-points>Wi-Fi 6</a>, <a href=/sell-used-wifi-6e-access-points>Wi-Fi 6E</a> and <a href=/sell-used-wifi-7-access-points>Wi-Fi 7</a> access points.",),
  ("If the access points were run by a controller, you may also be selling <a href=/sell-used-wlan-controllers>the WLAN controller</a>. Ruckus units are covered on our <a href=/sell-used-ruckus-access-points>Ruckus access points page</a>.",),
 ],
)

# ---------------------------------------------------------------- WIFI 6
P(
 slug="sell-used-wifi-6-access-points",
 label="Wi-Fi 6 access points",
 title="Sell Used Wi-Fi 6 Access Points in India | ProNetGear",
 desc="Sell surplus Wi-Fi 6 (802.11ax) access points: Ruckus R650, Cisco 9120AX, Aruba 500 Series, UniFi U6 Pro, Omada EAP660 HD and more.",
 kw="sell used Wi-Fi 6 access points, sell 802.11ax access point, sell Ruckus R650, sell Cisco 9120AX, sell UniFi U6 Pro, sell Aruba AP-515, Wi-Fi 6 AP buyer India",
 h1="Sell your used Wi-Fi 6 (802.11ax) access points",
 lead="Wi-Fi 6 is the generation most enterprise networks run today, so working Wi-Fi 6 access points in quantity are easy to place. Tell us what you have.",
 wa="Hi, I would like to sell Wi-Fi 6 access points. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "Wi-Fi 6 (802.11ax) access points were widely deployed from about 2019 onwards, and many organisations are now moving to Wi-Fi 6E or Wi-Fi 7 and releasing working Wi-Fi 6 units. These access points still serve offices, hotels, schools and events well, which is why we are interested in them.",
 ],
 models=[
  ("Ruckus", "R350, R350e, R550, R650, R750, R850; T350d, T350se, T350c, T750 (outdoor); H350, H550 (wall plate)", "Full part number with region suffix."),
  ("Cisco", "Catalyst 9105AX, 9115AX, 9120AX, 9130AX", "On-premises or Meraki-capable variants differ."),
  ("Aruba (HPE)", "500 Series: AP-503, AP-504, AP-505, AP-514, AP-515 and related models", "Say whether they ran under a controller or Aruba Central."),
  ("Ubiquiti UniFi", "U6+, U6 Lite, U6 Long-Range, U6 Pro, U6 Mesh, U6 In-Wall", "Release from your UniFi controller."),
  ("TP-Link Omada", "EAP610, EAP613, EAP620 HD, EAP650, EAP660 HD, EAP670, EAP683 UR, EAP655-Wall", "Standalone or controller-managed."),
  ("Juniper Mist", "AP12, AP32, AP33, AP43, AP63", "Cloud-claimed units must be released."),
 ],
 sections=[
  ("What to note about Wi-Fi 6 lots",
   "<p>Wi-Fi 6 access points cover 2.4 GHz and 5 GHz. If you have a mixed lot, separate the models in your list: a high-density ceiling AP and an entry-level unit from the same brand are priced differently.</p>"
   "<p>Power matters. Some Wi-Fi 6 models run on standard 802.3af or 802.3at PoE and some draw more for full performance. Let us know whether the lot comes with PoE injectors or the power adapters that were used in the original deployment.</p>"),
 ],
 factors=[
  "Model tier: high-density ceiling and outdoor units differ from entry-level indoor units",
  "PoE standard the units need, and whether injectors are included",
  "Quantity of each model, not only the total",
  "Management mode: standalone, controller or cloud, and whether it has been reset",
  "Physical condition, brackets and boxes",
  "Invoice and serial numbers",
 ],
 send=SEND_COMMON + ["PoE injectors or power adapters that were used with the units"],
 faq=[
  ("Is Wi-Fi 6 still worth selling, or has it lost its value?",
   "Wi-Fi 6 is still widely deployed and working units remain in demand for offices, hotels and events. The offer depends on the model, quantity and condition, so send us the details and we will tell you."),
  ("Which Wi-Fi 6 access points do you buy?",
   "We look at Ruckus R-series and T-series, Cisco Catalyst 9100 series, Aruba 500 Series, Ubiquiti U6 series, TP-Link Omada EAP6xx series and Juniper Mist AP-series Wi-Fi 6 models, among others."),
  ("Should I include the PoE injectors and mounting kits?",
   "Yes. A complete lot with its power supplies, injectors and brackets is easier to assess and more useful to the next owner."),
  ("What if my Wi-Fi 6 access points are cloud-managed?",
   "They must be released from your cloud account before sale. Tell us how they were managed and whether they have been unclaimed."),
 ],
 related=[
  ("If you are upgrading rather than just clearing stock, our pages on <a href=/sell-used-wifi-6e-access-points>Wi-Fi 6E</a> and <a href=/sell-used-wifi-7-access-points>Wi-Fi 7</a> access points cover those generations, and the <a href=/sell-used-wifi-access-points>other-brand access points page</a> covers older Wi-Fi 5 lots.",),
  ("Ruckus owners can read the <a href=/sell-used-ruckus-access-points>Ruckus access points page</a>, and anyone with a PoE budget question may want the <a href=/sell-used-poe-switches>PoE switches page</a>.",),
 ],
)

# ---------------------------------------------------------------- WIFI 6E
P(
 slug="sell-used-wifi-6e-access-points",
 label="Wi-Fi 6E access points",
 title="Sell Used Wi-Fi 6E Access Points in India | ProNetGear",
 desc="Sell surplus Wi-Fi 6E (6 GHz) access points: Ruckus R760, Cisco 9164I, Aruba AP-635, UniFi U6 Enterprise, Omada EAP690E and more.",
 kw="sell used Wi-Fi 6E access points, sell 6 GHz access point, sell Ruckus R760, sell Cisco 9164I, sell Aruba AP-635, sell UniFi U6 Enterprise, Wi-Fi 6E buyer India",
 h1="Sell your used Wi-Fi 6E (6 GHz) access points",
 lead="Wi-Fi 6E access points add the 6 GHz band. If you have working units surplus to your needs, we can look at the lot.",
 wa="Hi, I would like to sell Wi-Fi 6E access points. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "Wi-Fi 6E extends Wi-Fi 6 into the 6 GHz band, giving three radios: 2.4, 5 and 6 GHz. Organisations that bought Wi-Fi 6E access points sometimes scale a project back or move straight on to Wi-Fi 7, which leaves working units to sell.",
 ],
 models=[
  ("Ruckus", "R560, R760", "Region SKU matters for 6 GHz."),
  ("Cisco and Cisco Meraki", "Catalyst 9136I, 9162I, 9164I, 9166I, 9166D1; 9163E (outdoor)", "The 9162, 9164 and 9166 share hardware for on-premises or Meraki cloud use, so state which mode the units were in."),
  ("Aruba (HPE)", "610 Series (AP-615), 630 Series (AP-635), 650 Series (AP-655); AP-675 and AP-677 (outdoor); 600R remote", "Say whether they ran under a controller or Aruba Central."),
  ("Ubiquiti UniFi", "U6 Enterprise", "Release from your UniFi controller."),
  ("TP-Link Omada", "EAP690E HD", "Standalone or controller-managed."),
  ("Juniper Mist", "AP24, AP34, AP45, AP64", "Cloud-claimed units must be released."),
 ],
 sections=[
  ("6 GHz in India: why the region variant matters",
   "<p>India's Department of Telecommunications notified, on 21 January 2026, licence-exempt use of the lower 6 GHz band (5925 to 6425 MHz) for low-power indoor and very-low-power outdoor systems, which covers Wi-Fi 6E and Wi-Fi 7. The upper 6 GHz band (6425 to 7125 MHz) was not delicensed.</p>"
   "<p>Because 6 GHz rules differ from country to country, Wi-Fi 6E access points are sold in regional variants. A unit configured for another region may not be usable here as shipped. Please send the full part number and, if you know it, the regulatory domain the units were configured for.</p>"),
  ("Wi-Fi 6E access points are often cloud-tied",
   "<p>Several Wi-Fi 6E families, such as the Cisco 9162, 9164 and 9166 and Juniper Mist units, are commonly managed from a cloud platform. Please tell us whether yours were, and whether they have been released from your account.</p>"),
 ],
 factors=[
  "Full part number and region variant, which decide whether 6 GHz is usable here",
  "Management mode: standalone, controller or cloud, and release status",
  "Quantity of each model, not only the total",
  "Whether the units are complete with PoE injectors, brackets and boxes",
  "Physical condition and age",
  "Invoice and serial numbers",
 ],
 send=SEND_COMMON + ["Regulatory domain or region the units were configured for, if you know it"],
 faq=[
  ("Can Wi-Fi 6E be used in India?",
   "India's DoT notified licence-exempt use of the lower 6 GHz band (5925 to 6425 MHz) for low-power indoor and very-low-power outdoor systems in January 2026. The upper band is not delicensed. Regional variants of the hardware still matter, so send the full part number."),
  ("Which Wi-Fi 6E access points do you buy?",
   "We look at Ruckus R560 and R760, Cisco Catalyst 9136, 9162, 9164 and 9166 series, Aruba AP-615, AP-635 and AP-655, UniFi U6 Enterprise, TP-Link EAP690E HD and Juniper Mist AP24, AP34, AP45 and AP64, among others."),
  ("Do Wi-Fi 6E units from another country work here?",
   "Not necessarily. Wi-Fi 6E hardware is sold in region-specific variants, and a unit set for another regulatory domain may not be usable as shipped. Tell us the part number and where you bought the units."),
  ("My Cisco 9164 or 9166 ran on Meraki. Can I still sell it?",
   "A unit claimed in a Meraki organisation must first be removed from its network and unclaimed by the owner. Once it is released, send us the details."),
 ],
 related=[
  ("If you are also holding older or newer units, see our pages on <a href=/sell-used-wifi-6-access-points>Wi-Fi 6</a> and <a href=/sell-used-wifi-7-access-points>Wi-Fi 7</a> access points, or the <a href=/sell-used-ruckus-access-points>Ruckus access points page</a> for R560 and R760 specifics.",),
  ("Controllers and cloud accounts often go together with the APs; our <a href=/sell-used-wlan-controllers>WLAN controllers page</a> explains what we look at there.",),
 ],
)

# ---------------------------------------------------------------- WIFI 7
P(
 slug="sell-used-wifi-7-access-points",
 label="Wi-Fi 7 access points",
 title="Sell Used Wi-Fi 7 Access Points in India | ProNetGear",
 desc="Sell surplus Wi-Fi 7 (802.11be) access points: Ruckus R770, Cisco CW9176I, Aruba AP-735, UniFi U7 Pro, Omada EAP770 and more.",
 kw="sell used Wi-Fi 7 access points, sell 802.11be access point, sell Ruckus R770, sell UniFi U7 Pro, sell Cisco CW9176I, sell Aruba AP-735, Wi-Fi 7 AP buyer India",
 h1="Sell your surplus Wi-Fi 7 (802.11be) access points",
 lead="Wi-Fi 7 is the newest generation. If you have unused or lightly used units from a cancelled rollout or an over-order, we can make an offer.",
 wa="Hi, I would like to sell Wi-Fi 7 access points. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "Wi-Fi 7 (802.11be) adds wider 320 MHz channels, multi-link operation and 4K-QAM on top of the 6 GHz capability introduced with Wi-Fi 6E. These access points are recent, so surplus tends to be nearly new, often with boxes and accessories intact, which makes it straightforward to assess.",
 ],
 models=[
  ("Ruckus", "R370, R575, R670, R770 (indoor); H670 (wall plate); T670 and T670sn (outdoor)", "Full part number with region suffix."),
  ("Cisco and Cisco Meraki", "CW9172I and CW9172H, CW9174I and CW9174E, CW9176I, CW9178I; CW9179F (outdoor)", "State whether the units were claimed in a cloud dashboard."),
  ("Aruba (HPE)", "730 Series: AP-734, AP-735", "These units need Aruba Central or AOS 10.7, so tell us how they were deployed."),
  ("Ubiquiti UniFi", "U7 Lite, U7 LR, U7 Pro, U7 Pro Max, U7 Pro XG, U7 Pro XGS, U7 Pro Wall, U7 Pro XG Wall, U7 Outdoor, U7 Pro Outdoor, U7 Industrial", "Release from your UniFi controller."),
  ("TP-Link Omada", "EAP720, EAP723, EAP727, EAP770, EAP773, EAP783, EAP787, EAP772-Outdoor, EAP775-Wall", "Standalone or controller-managed."),
  ("Juniper Mist", "AP36, AP47, AP66", "Cloud-claimed units must be released."),
 ],
 sections=[
  ("Wi-Fi 7 lots: what we look for",
   "<p>Because the generation is new, the details matter. Tell us how long the units were in service, whether they were ever deployed, and whether the original boxes, PoE injectors and mounting kits are still with them.</p>"
   "<p>Many Wi-Fi 7 access points want more power than older models and some are designed for higher-speed multigigabit uplinks. If you are also selling the switches that powered them, our <a href=/sell-used-poe-switches>PoE switches page</a> and <a href=/sell-used-10g-switches>10G switches page</a> may be relevant.</p>"
   "<p>Wi-Fi 7 also uses the 6 GHz band. India's lower 6 GHz band was delicensed in January 2026, but hardware is sold in regional variants, so please include the full part number.</p>"),
 ],
 factors=[
  "Whether the units are unused, lightly used or long-serving",
  "Full part number and region variant",
  "Complete retail packaging, injectors and mounting kits",
  "Cloud or platform ties, and whether the units have been released",
  "Quantity of each model, not only the total",
  "Invoice and serial numbers",
 ],
 send=SEND_COMMON + ["Date of purchase and whether the units were ever installed"],
 faq=[
  ("Do you buy nearly new or boxed Wi-Fi 7 access points?",
   "Yes. Unused or lightly used units from over-orders or cancelled projects are welcome. Send the model, quantity and photos of the labels and boxes."),
  ("Which Wi-Fi 7 access points do you buy?",
   "We look at Ruckus R770, R670, R575 and R370, Cisco CW9172, CW9174, CW9176 and CW9178, Aruba AP-734 and AP-735, the UniFi U7 range, TP-Link Omada EAP7xx series and Juniper Mist AP36, AP47 and AP66, among others."),
  ("Can Wi-Fi 7 be used in India?",
   "Wi-Fi 7 uses the 6 GHz band alongside 2.4 and 5 GHz. India notified the lower 6 GHz band (5925 to 6425 MHz) as licence-exempt for low-power indoor and very-low-power outdoor use in January 2026. Regional hardware variants still matter."),
  ("My Aruba 730 Series access points were on Aruba Central. Is that a problem?",
   "Tell us how they were deployed. Cloud or platform ties affect whether the next owner can use the units, so any account release steps should be done before sale."),
 ],
 related=[
  ("Wi-Fi 7 sits at the top of a range; the pages on <a href=/sell-used-wifi-6e-access-points>Wi-Fi 6E</a> and <a href=/sell-used-wifi-6-access-points>Wi-Fi 6</a> access points cover the generations before it, and <a href=/sell-used-ruckus-access-points>Ruckus owners can start here</a>.",),
  ("Selling a complete network upgrade? See the pages on <a href=/sell-used-wlan-controllers>WLAN controllers</a> and <a href=/sell-used-networking-equipment>all the equipment we buy</a>.",),
 ],
)

# ---------------------------------------------------------------- CONTROLLERS
P(
 slug="sell-used-wlan-controllers",
 label="WLAN controllers",
 title="Sell Used WLAN Controllers in India | ProNetGear",
 desc="Sell surplus wireless LAN controllers: Ruckus ZoneDirector and SmartZone, Cisco 5520, 3504 and 9800, Aruba and Omada. Working units, Delhi NCR.",
 kw="sell used wireless controller, sell Ruckus ZoneDirector, sell Ruckus SmartZone, sell Cisco 5520 controller, sell Cisco 9800 controller, sell WLAN controller India, Aruba controller resale",
 h1="Sell your used WLAN controllers",
 lead="Ruckus ZoneDirector and SmartZone, Cisco wireless LAN controllers, Aruba and Omada controllers: if the access points are being retired, the controller may be worth selling too.",
 wa="Hi, I would like to sell a WLAN controller. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "A wireless LAN controller manages a group of access points: configuration, channels, roaming and guest access. When a network is refreshed, the controller is often left with working hardware that someone else with the same access points could use.",
  "Controllers differ from other gear because their value depends on licences and firmware, not only the hardware. This page explains what we look at.",
 ],
 models=[
  ("Ruckus ZoneDirector", "ZoneDirector 1000, 1100, 1200, 3000, 5000", "AP licences are generally tied to the unit. Tell us the licensed AP count."),
  ("Ruckus SmartZone", "SmartZone 100 (SZ100), SZ104, SZ124, SZ144, SZ300", "Tell us the firmware and the licences that remain. Virtual SmartZone (vSZ) is software, not a hardware sale."),
  ("Cisco AireOS", "2504, 3504, 5508, 5520, 8540", "AireOS controllers are older; AP licence portability is limited."),
  ("Cisco Catalyst 9800", "9800-L, 9800-40, 9800-80; CW9800M, CW9800H1, CW9800H2", "Tell us the software version and licences."),
  ("Aruba (HPE)", "Aruba 7000 and 7200 Series mobility controllers", "State the model and licence state."),
  ("Ubiquiti and TP-Link", "UniFi Cloud Key and Dream Machine; Omada OC200 and OC300 hardware controllers", "Release from your site or account before sale."),
 ],
 sections=[
  ("Why licences decide the value",
   "<p>Many controllers are sold with licences that allow a set number of access points to be managed. These licences are often bound to the individual unit. On Cisco AireOS, for example, perpetual AP licences can be moved only between the 3504, 5520 and 8540 models, not across the whole family.</p>"
   "<p>For ZoneDirector and SmartZone, tell us how many APs the unit is licensed for and what firmware it is running. Because firmware and support entitlements can depend on an active vendor account, a controller with the old software it was last running is easier to assess than one whose state you are unsure of.</p>"),
  ("Before you sell",
   "<p>Back up your configuration if you want to keep it, then reset the controller to factory defaults, and remove any cloud or account registration where one exists. Do not send us credentials; we can talk through the reset steps for your model.</p>"),
 ],
 factors=[
  "Model, and whether it is current or end-of-sale",
  "Licensed AP count and whether the licences are tied to the unit",
  "Firmware version and whether the controller has been reset",
  "Whether you are also selling compatible access points as one lot",
  "Physical condition and included accessories: power cables, rack ears, console cable",
  "Invoice and serial number",
 ],
 send=SEND_COMMON + ["Licensed AP count and software or firmware version"],
 faq=[
  ("Which wireless controllers do you buy?",
   "We look at Ruckus ZoneDirector 1000, 1100, 1200, 3000 and 5000, Ruckus SmartZone appliances, Cisco AireOS and Catalyst 9800 controllers, Aruba 7000 and 7200 Series controllers, and hardware controllers such as UniFi Cloud Key and Omada OC200 and OC300."),
  ("Do the AP licences transfer with the controller?",
   "Licences are usually tied to the controller they were issued for. On Cisco AireOS, perpetual AP licences can be moved only between the 3504, 5520 and 8540. Tell us the licence state and we will assess the unit."),
  ("Should I sell the controller together with the access points?",
   "Often yes. A controller with a matching set of access points is more useful to the next owner than either on its own. Send both lists."),
  ("Do you buy virtual controllers such as vSZ?",
   "Virtual controllers are software and licences, not hardware, and licences are generally not transferable between owners. We are interested in hardware controller appliances."),
  ("How do I wipe a controller before selling it?",
   "Back up what you need, then reset the unit to factory defaults using the vendor's reset procedure and remove any account registration. If you are unsure, message us the model and we will point you to what to check."),
 ],
 related=[
  ("The access points the controller managed may be worth selling too: see <a href=/sell-used-ruckus-access-points>Ruckus access points</a> and <a href=/sell-used-wifi-access-points>other-brand access points</a>.",),
  ("For the switches that powered them, read about <a href=/sell-used-poe-switches>selling PoE switches</a>, or see <a href=/sell-used-networking-equipment>everything we buy</a>.",),
 ],
)

# ---------------------------------------------------------------- POE SWITCHES
P(
 slug="sell-used-poe-switches",
 label="Gigabit PoE switches",
 title="Sell Used PoE Switches in India | ProNetGear",
 desc="Sell surplus gigabit PoE, PoE+ and PoE++ managed switches: Ruckus ICX, Cisco Catalyst, Aruba, Juniper EX and more. Working units. Delhi NCR.",
 kw="sell used PoE switch, sell gigabit PoE switch India, sell Ruckus ICX 7150, sell Cisco Catalyst PoE switch, sell PoE+ switch, sell managed PoE switch, surplus PoE switch buyer",
 h1="Sell your used gigabit PoE switches",
 lead="Managed gigabit switches with PoE, PoE+ or PoE++ that power access points, cameras and phones. Working units and surplus lots welcome.",
 wa="Hi, I would like to sell PoE switches. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "PoE switches are the quiet workhorses of a Wi-Fi, CCTV or VoIP network, and they are usually replaced in batches when a site is upgraded or closed. If you have working 24- or 48-port PoE switches to clear, we can look at the lot.",
 ],
 models=[
  ("Ruckus ICX", "ICX 7150-24P (370 W PoE budget), ICX 7150-48PF (740 W PoE budget); ICX 7250, ICX 7450", "ICX 7450 48-port PoE+ models have 2 x 40G QSFP+ uplinks and stacking ports."),
  ("Cisco Catalyst", "2960-X and 2960-XR PoE+ models; 3650 and 3850 PoE models; 9200 and 9300 PoE models", "Say which licence level and whether the unit is stacked."),
  ("Cisco 350 and 550", "350 and 550 Series PoE managed switches", "Business-class models."),
  ("Aruba (HPE)", "2930F and 2930M PoE+ models; CX 6200 and CX 6300 PoE models", "State the exact SKU."),
  ("Juniper", "EX2300-P, EX3400 and EX4300 PoE models", "Confirm the PoE variant."),
  ("Others", "UniFi PoE switches, TP-Link JetStream and Omada PoE switches, Netgear and D-Link managed PoE", "Send the model."),
 ],
 sections=[
  ("PoE budget, not only port count",
   "<p>A 48-port switch is not necessarily able to power 48 devices. The total power budget decides how many access points or cameras it can run. For example, the Ruckus ICX 7150-24P has a 370 W PoE budget and the ICX 7150-48PF has 740 W. Tell us the exact model, including the PoE suffix, so we can read the right budget.</p>"
   "<p>Please also say which PoE standard the switch supports: PoE (802.3af), PoE+ (802.3at) or PoE++ (802.3bt). Newer Wi-Fi access points often need more power than older switches can supply per port.</p>"),
  ("Include the power supplies",
   "<p>Many PoE switches have removable or redundant power supplies, and a unit missing its PSU is worth much less. If the PoE power depends on an external supply or a second module, include it in the photos.</p>"),
 ],
 factors=[
  "Exact model and PoE suffix, and total PoE power budget",
  "PoE standard: 802.3af, 802.3at or 802.3bt",
  "Quantity and whether the switches were stacked or in a single site",
  "Port health: dead PoE ports, damaged SFP cages or bent pins lower the offer",
  "Included power supplies, stacking cables and rack-mount kits",
  "Whether the unit has been reset and is free of accounts or licence locks",
  "Invoice and serial numbers",
 ],
 send=SEND_COMMON + ["PoE standard and total power budget, if known"],
 faq=[
  ("Which PoE switches do you buy?",
   "We look at managed gigabit PoE, PoE+ and PoE++ switches from Ruckus ICX, Cisco Catalyst and 350/550 series, Aruba, Juniper EX and others. Send the exact model and quantity."),
  ("Do you buy unmanaged PoE switches?",
   "We are mainly interested in managed switches. If you have a lot of a business-grade unmanaged model, tell us the model and quantity and we will say whether it is something we can take."),
  ("Does the PoE power budget affect the price?",
   "Yes. The PoE budget decides how many devices a switch can power, so a 740 W model is different from a 370 W model even with the same port count. Include the full part number."),
  ("Should I reset the switch before selling?",
   "Yes, reset it to factory defaults and remove any stored configuration or cloud account first. We can advise on the reset procedure for your model."),
  ("Can I sell switches that are still in service?",
   "Yes, as long as they are working and will be taken out of service by the time we collect them. Tell us the timeline."),
 ],
 related=[
  ("If your switches ran at the edge of a faster network, our pages on <a href=/sell-used-10g-switches>10G switches</a> and <a href=/sell-used-40g-switches>40G switches</a> cover higher-speed models.",),
  ("The access points they powered are covered under <a href=/sell-used-wifi-access-points>Wi-Fi access points</a>, and you can see the switches we are currently selling in our <a href=/network-switches>network switches category</a>.",),
 ],
)

# ---------------------------------------------------------------- 10G SWITCHES
P(
 slug="sell-used-10g-switches",
 label="10G switches",
 title="Sell Used 10G Switches in India | ProNetGear",
 desc="Sell surplus 10 Gigabit switches: SFP+ and 10GBASE-T from Ruckus ICX, Cisco, Arista, Juniper, Aruba and more. Working units, Delhi NCR.",
 kw="sell used 10G switch, sell 10 Gigabit switch India, sell SFP+ switch, sell Ruckus ICX 7650, sell Arista 7050, sell Juniper QFX5100, sell 10GbE switch, surplus 10G switch buyer",
 h1="Sell your used 10G switches",
 lead="10 Gigabit access, aggregation and core switches, SFP+ or 10GBASE-T, in working condition. If a network or data-room upgrade left you with them, tell us.",
 wa="Hi, I would like to sell 10G switches. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "10G switches connect servers, storage, access-point uplinks and aggregation layers. They are usually replaced when a site moves to 25G or 100G, so working 10G units tend to come in groups. We are interested in both the fixed-port models and the multigig ones that carry 2.5G, 5G and 10G to Wi-Fi 6E and Wi-Fi 7 access points.",
 ],
 models=[
  ("Ruckus ICX", "ICX 7650 (multigig 2.5, 5 and 10G, with 4 x 40G QSFP+ on the 48P model); ICX 7750 (10 and 40 GbE aggregation); ICX 7450", "Tell us the exact SKU and the ports populated."),
  ("Arista", "7050TX (10GBASE-T), 7050SX (SFP+), 7050QX-32S (32 x QSFP+ plus 4 SFP+)", "State the airflow direction."),
  ("Juniper", "QFX5100 series, mixed 1, 10 and 40 GbE", "Confirm the port configuration."),
  ("Cisco", "Nexus 3064-X (48 SFP+ plus 4 QSFP+), Nexus 3064-T; Catalyst 3850 10G and 9300 multigig models", "State the airflow direction and licence level."),
  ("Aruba (HPE)", "CX 8320 and related 10G SFP+ models", "State the SKU."),
  ("Others", "UniFi aggregation switches, MikroTik CRS 10G models, Netgear and Dell 10G switches", "Send the model."),
 ],
 sections=[
  ("SFP+ or 10GBASE-T?",
   "<p>10G switches come in two main port styles. SFP+ switches take optical transceivers or direct-attach cables. 10GBASE-T switches have RJ45 ports and use copper Ethernet cable. The two are priced and used differently, so state which yours are.</p>"
   "<p>If your switches have SFP+ modules or DAC cables installed, say so. Transceivers sold with the switch can be part of the lot; our <a href=/sfp-and-fibre-optics>SFP modules and fibre category</a> shows the sort of modules we handle.</p>"),
  ("Data-centre airflow and power",
   "<p>Many data-centre switches come in front-to-back or back-to-front airflow versions, and some use hot-swap power supplies. Include the airflow direction, the number of PSUs and fans present, and their condition.</p>"),
 ],
 factors=[
  "Exact model, port type (SFP+, 10GBASE-T or multigig) and port count",
  "Airflow direction, number of power supplies and fans fitted",
  "Quantity and whether the lot includes transceivers or DAC cables",
  "Software and licence level, and whether the unit has been reset",
  "Port health and physical condition",
  "Invoice and serial numbers",
 ],
 send=SEND_COMMON + ["Port type, airflow direction and number of PSUs"],
 faq=[
  ("Which 10G switches do you buy?",
   "We look at SFP+ and 10GBASE-T switches from Ruckus ICX, Arista, Juniper, Cisco, Aruba and others, including Ruckus ICX 7650 multigig and Arista 7050 series models. Send the exact model."),
  ("Do you buy multigig (2.5G, 5G, 10G) switches?",
   "Yes, we are interested in multigig models such as Ruckus ICX 7650 that are used to power and uplink newer access points."),
  ("Should I include the SFP+ modules and DAC cables?",
   "Yes, tell us what is installed and send photos. Modules sold with the switch are part of the lot."),
  ("Do I need to reset the switch first?",
   "Reset it to factory defaults and remove any stored configuration. If you are unsure of the procedure, message us the model and we will point you to the steps."),
  ("Are 10G switches different from 40G switches?",
   "Yes. 10G switches use SFP+ or 10GBASE-T ports; 40G switches use QSFP+ ports. Some models, such as the Arista 7050QX-32S, have both. See our 40G switches page if your units are QSFP+."),
 ],
 related=[
  ("For switches with QSFP+ ports, our <a href=/sell-used-40g-switches>40G switches page</a> lists the models we look at, and the <a href=/sell-used-poe-switches>PoE switches page</a> covers access-layer units that power access points and cameras.",),
  ("You can also see the switches we have for sale in our <a href=/network-switches>network switches category</a>.",),
 ],
)

# ---------------------------------------------------------------- 40G SWITCHES
P(
 slug="sell-used-40g-switches",
 label="40G switches",
 title="Sell Used 40G Switches in India | ProNetGear",
 desc="Sell surplus 40 Gigabit QSFP+ switches: Cisco Nexus 3132Q and 3064, Arista 7050QX, Juniper QFX5100, Ruckus ICX 7750. Working units. Delhi NCR.",
 kw="sell used 40G switch, sell 40 Gigabit switch India, sell QSFP+ switch, sell Cisco Nexus 3132Q, sell Arista 7050QX, sell Juniper QFX5100, sell Nexus 3064, surplus 40GbE switch",
 h1="Sell your used 40G (QSFP+) switches",
 lead="Data-centre and aggregation switches with 40 Gigabit QSFP+ ports, in working condition. Tell us the model and quantity.",
 wa="Hi, I would like to sell 40G switches. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "40G QSFP+ switches were the aggregation and spine layer for many networks before 100G arrived. Companies moving up to 100G are often left with working 40G switches, and some of those can be broken out into four 10G links per port, which keeps them useful.",
 ],
 models=[
  ("Cisco Nexus", "Nexus 3064-X (48 SFP+ plus 4 QSFP+), 3064-T; Nexus 3132Q (32 QSFP+, each port 40G or 4 x 10G); Nexus 3264Q (64 QSFP+)", "State the airflow direction and software licence."),
  ("Arista", "7050QX-32S (32 x QSFP+ 40G plus 4 SFP+)", "State the airflow direction and PSUs."),
  ("Juniper", "QFX5100 series, including QFX5100-24Q (40GbE)", "Confirm the port configuration."),
  ("Ruckus ICX", "ICX 7750 (10 and 40 GbE aggregation); ICX 7850 (40 and 100G core); 40G uplink models of ICX 7450 and ICX 7650", "Tell us the exact SKU."),
  ("Others", "40G models from Aruba, Dell, Mellanox or other vendors", "Send the model and photos."),
 ],
 sections=[
  ("Breakout, optics and what is in the box",
   "<p>On many 40G switches a QSFP+ port can run as one 40G link or as four 10G links with a breakout cable. Say whether yours has been used that way, and whether the lot includes QSFP+ transceivers, DAC cables or breakout cables, which can be part of the sale. Our <a href=/sfp-and-fibre-optics>SFP modules and fibre category</a> covers the sort of optics we handle.</p>"
   "<p>Data-centre switches have airflow direction variants and hot-swap PSUs and fans. A unit missing a PSU or with a mismatched airflow fan is harder to place, so include photos of the back.</p>"),
  ("Software and licences",
   "<p>Some 40G platforms depend on a software licence level for features. Tell us what the unit was running and whether it has been reset. We do not need credentials, only the licence level.</p>"),
 ],
 factors=[
  "Exact model, QSFP+ port count and any 10G ports present",
  "Airflow direction, power supplies and fans fitted",
  "Quantity and whether QSFP+ optics, DAC or breakout cables are included",
  "Software and licence level, and whether the unit has been reset",
  "Port health and physical condition",
  "Invoice and serial numbers",
 ],
 send=SEND_COMMON + ["Port count, airflow direction and number of PSUs"],
 faq=[
  ("Which 40G switches do you buy?",
   "We look at Cisco Nexus 3064-X, 3132Q and 3264Q, Arista 7050QX-32S, Juniper QFX5100 series, Ruckus ICX 7750 and 7850, and others. Send the exact model and quantity."),
  ("Can 40G switch ports run at 10G?",
   "On many models a QSFP+ port can be split into four 10G links with a breakout cable, such as on the Cisco Nexus 3132Q. Support depends on the model, so check your switch's documentation."),
  ("Do you buy QSFP+ transceivers and DAC cables?",
   "Optics and cables that come with the switches can be part of the lot. Tell us what you have and send photos of the labels."),
  ("Is 40G obsolete?",
   "It is older than 100G, but 40G switches remain useful for aggregation and for breaking out to 10G. The offer depends on the model, condition and quantity."),
 ],
 related=[
  ("If your switches are 10G rather than 40G, use our <a href=/sell-used-10g-switches>10G switches page</a>. For access-layer units that power access points and cameras, see <a href=/sell-used-poe-switches>PoE switches</a>.",),
  ("Firewalls and routers often get retired in the same refresh: read about <a href=/sell-used-firewalls>selling firewalls</a> and <a href=/sell-used-routers>selling routers</a>.",),
 ],
)

# ---------------------------------------------------------------- FIREWALLS
P(
 slug="sell-used-firewalls",
 label="Firewalls",
 title="Sell Used Firewalls in India | ProNetGear",
 desc="Sell surplus network firewalls in working condition: FortiGate, Palo Alto, Cisco ASA and Firepower, Sophos, SonicWall, Cyberoam and more.",
 kw="sell used firewall India, sell FortiGate, sell Palo Alto firewall, sell Cisco ASA, sell Sophos XG, sell SonicWall, sell Cyberoam, firewall UTM buyer, surplus firewall",
 h1="Sell your used firewalls and UTM appliances",
 lead="Next-generation firewalls, UTMs and security gateways in working condition, from small-office units to data-centre appliances. We buy surplus quantities.",
 wa="Hi, I would like to sell firewalls. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "Firewalls are replaced for many reasons: a vendor change, licence expiry, a branch closing or a bandwidth upgrade. If the appliance still works, it may be reusable by someone with a lab, a small site, or a managed-service setup. We buy firewalls and UTMs from businesses and integrators who have them surplus.",
 ],
 models=[
  ("Fortinet", "FortiGate 60 series, 100 series and 200 series (for example 60E, 60F, 100E, 100F, 200E)", "Say whether FortiCare support is still active."),
  ("Palo Alto Networks", "PA-220, PA-820 and larger PA series", "Release licences and deregister before sale where possible."),
  ("Cisco", "ASA 5506-X, 5508-X and 5516-X; Firepower 1010, 1120 and 2110", "State the software image and licence state."),
  ("Sophos and Cyberoam", "Sophos XG and XGS series; Cyberoam CR series (for example the CR500iNG-XP we stock)", "Cyberoam is Sophos-owned."),
  ("SonicWall", "TZ and NSA series", "Say what subscriptions remain."),
  ("WatchGuard, Juniper, Check Point", "Firebox T and M series; Juniper SRX300 and SRX340; Check Point 1500 and 3100 series", "Send the model."),
 ],
 sections=[
  ("Licences, subscriptions and registration",
   "<p>A firewall's hardware is only part of what makes it useful. Many vendors tie security subscriptions, firmware downloads and support entitlements to the original registered owner and the serial number, and these may not transfer to a new owner. Tell us what is still active, what has expired, and whether the appliance is still registered to your account.</p>"
   "<p>Before sale, back up any configuration you want to keep, then factory-reset the appliance and remove it from any cloud management or registration account where the vendor allows it. Configurations contain network details and credentials, so make sure the unit has been wiped before it leaves your site.</p>"),
 ],
 factors=[
  "Model and generation, and whether it is end-of-sale",
  "Subscription and support state: active, expired or not applicable",
  "Quantity and whether the lot includes power adapters, rack ears and cables",
  "Whether the unit has been factory-reset and deregistered",
  "Physical condition and port health",
  "Invoice and serial numbers",
 ],
 send=SEND_COMMON + ["Software version and subscription state, if known"],
 faq=[
  ("Which firewalls do you buy?",
   "We look at Fortinet FortiGate, Palo Alto Networks, Cisco ASA and Firepower, Sophos and Cyberoam, SonicWall, WatchGuard, Juniper SRX and Check Point appliances. Send the model and quantity."),
  ("Do subscriptions and licences transfer to a new owner?",
   "Often not. Vendors commonly tie subscriptions and support to the original registered owner. Tell us what is still active and we will take it into account."),
  ("How should I wipe a firewall before selling?",
   "Back up the configuration you need, then factory-reset the unit and remove it from any vendor cloud or registration account where possible. Firewall configurations hold sensitive data, so make sure it has been wiped."),
  ("Do you buy firewalls that are still under vendor support?",
   "Yes, tell us the support state and expiry. Support contracts may not be transferable, so we treat them as something for you to check with the vendor."),
  ("Do you buy Cyberoam appliances?",
   "Yes. We stock a Cyberoam CR500iNG-XP ourselves, so we understand these units. Send the model, quantity and firmware."),
 ],
 related=[
  ("A firewall refresh usually involves other gear: see our pages on <a href=/sell-used-routers>selling routers</a>, <a href=/sell-used-poe-switches>PoE switches</a> and <a href=/sell-used-10g-switches>10G switches</a>.",),
  ("You can see what we currently have for sale in our <a href=/routers-and-firewalls>routers and firewalls category</a>.",),
 ],
)

# ---------------------------------------------------------------- ROUTERS
P(
 slug="sell-used-routers",
 label="Routers",
 title="Sell Used Routers in India | ProNetGear",
 desc="Sell surplus enterprise and branch routers in working condition: Cisco ISR, MikroTik, Ubiquiti EdgeRouter, Juniper, TP-Link Omada and more.",
 kw="sell used router India, sell Cisco ISR, sell Cisco 4331, sell MikroTik router, sell EdgeRouter, sell Juniper router, sell enterprise router, surplus router buyer",
 h1="Sell your used enterprise and branch routers",
 lead="Business-grade routers in working condition: branch and edge routers, load-balancing VPN routers and WAN aggregation. Surplus quantities welcome.",
 wa="Hi, I would like to sell routers. Model: ___ Quantity: ___ Condition: ___",
 intro=[
  "Routers are retired when a WAN circuit changes, a branch network is consolidated or a provider replaces customer equipment. Business-grade routers that still work can be reused for another site, lab or event network. We buy them in quantity.",
 ],
 models=[
  ("Cisco", "ISR 4000 series (4321, 4331, 4351, 4431, 4451); ISR G2 (1900, 2900, 3900); ASR 1000; 800 series", "State the licence and software state."),
  ("MikroTik", "CCR series, RB4011, hEX", "Send the exact model."),
  ("Ubiquiti", "EdgeRouter (ER-X, ER-4, ER-12, ER-Infinity); UniFi Dream Machine and Dream Machine Pro", "Release from your account."),
  ("Juniper", "SRX and MX series branch and edge routers", "Send the model."),
  ("TP-Link and others", "TP-Link load-balance routers (for example TL-ER5120, TL-R480T+ and TL-R470T+, which we also stock); Huawei AR series", "Send the model."),
 ],
 sections=[
  ("What makes a router easy to buy",
   "<p>Routers carry sensitive data: routing tables, VPN keys, passwords. Reset yours to factory defaults before it leaves your site, and tell us you have done so. Where the router was provided by a carrier or ISP, it is usually the provider's property and we cannot buy it.</p>"
   "<p>Tell us the interfaces and the modules fitted, such as WAN or SFP cards, as router lots are often valued on their module configuration. Also say whether you have the original licence documents, since some routers' feature sets depend on software licences.</p>"),
 ],
 factors=[
  "Model and generation, and whether it is end-of-sale",
  "Installed modules, interface cards and memory",
  "Quantity and whether the lot includes power supplies and rack kits",
  "Software image and licence state, and whether the unit has been reset",
  "Physical condition and port health",
  "Invoice and serial numbers, and confirmation the router is not carrier-owned",
 ],
 send=SEND_COMMON + ["Installed modules and software version"],
 faq=[
  ("Which routers do you buy?",
   "We look at business-grade routers from Cisco ISR and ASR families, MikroTik, Ubiquiti EdgeRouter and UniFi, Juniper, TP-Link Omada and Huawei AR series, among others. Send the exact model and quantity."),
  ("Do you buy ISP-supplied routers?",
   "No. Routers supplied by a carrier or ISP are normally the provider's property and we cannot buy them. We can buy routers that your organisation owns and can show an invoice for."),
  ("Do you buy home or consumer routers?",
   "We focus on business-grade routers. If you have a large lot of consumer models, message us the model and quantity and we will tell you whether it is something we can consider."),
  ("How should I wipe a router before selling it?",
   "Reset it to factory defaults and remove stored configs, VPN keys and credentials. For some platforms there are extra steps, so message us the model if you are not sure."),
  ("Do router licences transfer?",
   "It depends on the vendor. Some feature licences are tied to the device or the original owner. Tell us what you have and we will take it into account."),
 ],
 related=[
  ("Routers are often replaced alongside the security layer: see our <a href=/sell-used-firewalls>firewalls page</a>, and our <a href=/routers-and-firewalls>routers and firewalls category</a> for what we have in stock.",),
  ("Selling switches too? The pages on <a href=/sell-used-poe-switches>PoE switches</a> and <a href=/sell-used-10g-switches>10G switches</a> explain what to send.",),
 ],
)
