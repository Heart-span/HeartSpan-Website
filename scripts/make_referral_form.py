"""Generate the HeartSpan referral form artboard (Referral.dc.html).

Usage: python3 scripts/make_referral_form.py docs/forms/holter-source
(it borrows the header and footer from Consent.dc.html in the same folder).

Fields carry data-field (text) or data-check (checkbox) so the PDF renderer
can overlay fillable form fields in the same places.
"""
import sys
from pathlib import Path

out = Path(sys.argv[1])
template = (out / "Consent.dc.html").read_text()
head = template[: template.index("<x-dc>")].replace("<title>Consent for Holter monitoring</title>", "<title>Referral and request form</title>")
helmet = template[template.index("<x-dc>"): template.index("</helmet>") + len("</helmet>")]
helmet = helmet.replace("li::marker{color:#147D8D;font-weight:700}\n", "")
strip = template[template.index('  <div aria-hidden="true" style="display: flex; height: 8px">'): template.index('  <div style="padding: 24px 64px 0;')]
strip = strip.replace(">Consent form</div>", ">For referring doctors</div>").replace(">Holter monitoring</div>", ">Referrals</div>").replace("padding: 28px 64px 0", "padding: 26px 56px 0")
foot = template[template.index('  <div style="margin-top: auto;'):].replace("HS-HOL-05", "HS-REF-01").replace("padding: 0 64px 32px", "padding: 0 56px 28px")

L = 'font-size: 11.5px; font-weight: 700; color: #102B50; line-height: 1.3'
BOX = 'height: 20px; border-bottom: 1px solid #8A97A8'


def field(label, name, span=1, lines=1):
    boxes = "".join(f'<div data-field="{name}{"" if lines == 1 else f"_{i+1}"}" style="{BOX}"></div>' for i in range(lines))
    return f'<div style="grid-column: span {span}"><div style="{L}">{label}</div>{boxes}</div>'


def check(label, name, bold=False):
    weight = "; font-weight: 700; color: #102B50" if bold else ""
    return (f'<span style="display: inline-flex; gap: 6px; align-items: center; white-space: nowrap{weight}">'
            f'<span data-check="{name}" aria-hidden="true" style="width: 13px; height: 13px; border: 1.5px solid #102B50; border-radius: 3px; flex: none"></span>{label}</span>')


def blank(name, w):
    return f'<span data-field="{name}" style="display: inline-block; width: {w}px; height: 18px; border-bottom: 1px solid #8A97A8; vertical-align: bottom"></span>'


def section(num, title, inner):
    return f'''    <div>
      <div style="display: flex; gap: 8px; align-items: baseline; border-bottom: 1.5px solid #102B50; padding-bottom: 3px; margin-bottom: 7px"><span style="font-weight: 800; color: #147D8D; font-size: 13px">{num}</span><span style="font-weight: 800; color: #102B50; font-size: 14px">{title}</span></div>
{inner}
    </div>'''


G = lambda cols, inner, gap=8: f'      <div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); column-gap: 18px; row-gap: {gap}px">{inner}</div>'
ROW = lambda inner: f'      <div style="display: flex; flex-wrap: wrap; column-gap: 18px; row-gap: 6px; align-items: center">{inner}</div>'

def req_row(left, right):
    return f'      <div style="display: grid; grid-template-columns: 250px 1fr; column-gap: 14px; align-items: start">{left}<div style="display: flex; flex-wrap: wrap; column-gap: 16px; row-gap: 4px; align-items: center">{right}</div></div>'


def sub(text):
    return f'<div style="font-size: 11.5px; color: #4A5872; padding-left: 19px">{text}</div>'


def stack(*parts, gap=6):
    return f'      <div style="display: flex; flex-direction: column; gap: {gap}px">\n' + "\n".join(parts) + '\n      </div>'


request = stack(
    req_row(f'<div>{check("Paediatric cardiology consultation", "req_consult", True)}{sub("Under 18. ECG, and echo if needed.")}</div>',
            f'<span>Cardiologist:</span>{check("Dr Shilpa Marathe", "doc_marathe")}{check("Next available", "doc_next")}'),
    req_row(f'<div>{check("Holter monitor", "req_holter", True)} <span style="color: #4A5872">(any age)</span></div>',
            f'{check("24 hours", "holter_24")}{check("48 hours", "holter_48")}{check("Other:", "holter_other")}{blank("holter_other_text", 110)}'),
    req_row(f'<div>{check("Event monitor", "req_event", True)} <span style="color: #4A5872">(any age)</span></div>',
            f'<span>Duration (days):</span>{blank("event_days", 80)}'),
    req_row('<div style="font-weight: 700; color: #102B50; padding-left: 19px">Urgency</div>',
            f'{check("Routine", "urg_routine")}{check("Within 2 weeks", "urg_soon")}<span style="color: #4A5872">Urgent? Please call us.</span>'),
)

patient = stack(
    G(6, "".join([
        field("First name", "pt_first", 2), field("Last name", "pt_last", 2), field("Date of birth", "pt_dob", 2),
        field("Phone", "pt_phone", 2), field("Email", "pt_email", 2), field("Medicare number", "pt_medicare", 2),
        field("Address", "pt_address", 4), field("Parent or guardian (under 18)", "pt_guardian", 2),
    ])),
    ROW(f'<span style="font-weight: 700; color: #102B50">Interpreter needed?</span>{check("No", "interp_no")}{check("Yes, language:", "interp_yes")}{blank("interp_lang", 150)}'),
)

clinical = stack(
    G(1, field("Reason for referral and the question you'd like answered", "reason", 1, 2)),
    '      <div style="font-weight: 700; color: #102B50">Symptoms or findings</div>\n'
    + G(4, "".join(check(l, n) for l, n in [
        ("Palpitations", "sx_palp"), ("Syncope/presyncope", "sx_syncope"), ("Chest pain", "sx_chest"), ("Murmur", "sx_murmur"),
        ("Dyspnoea", "sx_sob"), ("Abnormal ECG", "sx_ecg"), ("Family history", "sx_fhx"), ("Known CHD", "sx_chd")]), 5),
    G(1, field("Relevant history and current medicines", "history", 1, 2)),
    G(2, field("Allergies", "allergies", 1)
      + f'<div style="display: flex; gap: 14px; align-items: flex-end"><span style="font-weight: 700; color: #102B50">Pacemaker or ICD?</span>{check("No", "device_no")}{check("Yes", "device_yes")}</div>'),
    ROW('<span style="font-weight: 700; color: #102B50">Results attached:</span>' + "".join(check(l, n) for l, n in [
        ("ECG", "att_ecg"), ("Echocardiogram", "att_echo"), ("Previous Holter", "att_holter"), ("Bloods", "att_bloods"), ("Letters", "att_letters")])),
)

doctor = stack(
    G(6, "".join([
        field("Referring doctor", "dr_name", 2), field("Provider number", "dr_provider", 2), field("Phone", "dr_phone", 2),
        field("Practice name and address", "dr_address", 4), field("Fax or email for reports", "dr_contact", 2),
        field("Copy report to GP (if different)", "dr_gp", 3), field("Signature", "dr_sig_line", 2), field("Date", "dr_date", 1),
    ])),
    ROW(f'<span style="font-weight: 700; color: #102B50">Referral valid for:</span>{check("12 months", "valid_12")}{check("Indefinitely", "valid_indef")}{check("Other:", "valid_other")}{blank("valid_other_text", 110)}'),
)

body = f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; background: #ffffff; display: flex; flex-direction: column; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #222B3A; font-size: 13px; line-height: 1.4">
{strip.rstrip()}

  <div style="padding: 12px 56px 0; display: flex; flex-direction: column; gap: 10px">
    <div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px">
      <div>
        <h1 style="margin: 0; font-size: 28px; line-height: 1.15; font-weight: 800; color: #102B50; letter-spacing: -0.02em">Referral and request form</h1>
      </div>
      <div style="background: #E8F3F4; border-radius: 10px; padding: 8px 14px; font-size: 12.5px; line-height: 1.45; flex: none">
        <div style="font-weight: 700; color: #102B50">Type in or print, then send with results to:</div>
        <div><strong style="color: #0F6B79">Fax</strong> (07) 5527 8438</div>
        <div><strong style="color: #0F6B79">Email</strong> admin@auspaeds.com.au</div>
        <div><strong style="color: #0F6B79">Phone</strong> (07) 5539 4961</div>
      </div>
    </div>
{section("01", "Request", request)}
{section("02", "Patient details", patient)}
{section("03", "Clinical details", clinical)}
{section("04", "Referring doctor", doctor)}
    <p style="margin: 0; font-size: 12px; color: #4A5872">Suspected acute coronary syndrome or ongoing chest pain: send to the nearest emergency department.</p>
  </div>

{foot[:foot.index("</x-dc>")].rstrip()}
'''
script = foot[foot.index("</x-dc>"):]
(out / "Referral.dc.html").write_text(head + helmet + "\n" + body + script)
