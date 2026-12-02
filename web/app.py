import streamlit as st
import requests
import json
import base64
import html
import time
import io
from PIL import Image, ImageFile

st.set_page_config(page_title="Green Guard AI", page_icon="🛡️", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');
:root { --leaf:#276749; --deep:#153e2d; --mint:#e8f5ec; }
.stApp { background: radial-gradient(circle at 10% 5%,#e7f5e9 0,transparent 30%), linear-gradient(150deg,#f7fbf7,#edf5ef 55%,#f8faf7); }
.block-container {max-width:900px;padding-top:1.5rem;padding-bottom:3rem}
html, body, [class*="css"] {font-family:'DM Sans',sans-serif}
.pc-hero {position:relative;overflow:hidden;padding:30px 28px;border-radius:26px;background:linear-gradient(125deg,rgba(20,75,48,.96),rgba(48,117,75,.88));border:1px solid rgba(255,255,255,.35);box-shadow:0 18px 45px rgba(27,74,49,.18);color:white;margin-bottom:18px}
.pc-hero h1 {font-family:'Playfair Display',serif;color:#fff;margin:0;font-size:2.65rem;letter-spacing:-.7px}
.pc-hero p {color:#e1f3e5;margin:8px 0 0;font-size:1rem}
.pc-kicker {font-size:.72rem;letter-spacing:2px;text-transform:uppercase;color:#c8e6ce;font-weight:700;margin-bottom:9px}
.pc-leaf {position:absolute;font-size:38px;opacity:.82;filter:drop-shadow(0 8px 12px #0b2d1c55);animation:leafFloat 5s ease-in-out infinite}
.leaf-a {right:12%;top:17%;animation-delay:0s}.leaf-b {right:27%;bottom:12%;font-size:25px;animation-delay:1.4s}.leaf-c {right:5%;bottom:18%;font-size:20px;animation-delay:2.1s}
@keyframes leafFloat {0%,100%{transform:translate3d(0,0,0) rotate(-8deg)}50%{transform:translate3d(9px,-15px,0) rotate(13deg)}}
.pc-section {font-weight:800;color:#1d4932;font-size:1.12rem;margin:22px 0 10px}
.pc-glass {background:rgba(255,255,255,.66);border:1px solid rgba(255,255,255,.88);border-radius:20px;padding:17px 19px;margin:10px 0;box-shadow:0 10px 28px rgba(36,74,49,.08);backdrop-filter:blur(14px);transition:transform .25s ease,box-shadow .25s ease;animation:cardIn .55s ease both}
.pc-glass:hover {transform:translateY(-3px);box-shadow:0 15px 34px rgba(36,74,49,.13)}
@keyframes cardIn {from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
.pc-label {font-size:.75rem;text-transform:uppercase;letter-spacing:1.2px;color:#64816d;font-weight:700}
.pc-value {font-size:1.2rem;color:#173f2b;font-weight:800;margin-top:4px}
.pc-chip {display:inline-block;background:#e2f3e7;color:#24613b;border-radius:999px;padding:5px 11px;font-size:.8rem;font-weight:700;margin:4px 5px 0 0}
div[data-testid="stVerticalBlockBorderWrapper"] {background:rgba(255,255,255,.62);border:1px solid rgba(255,255,255,.9);border-radius:20px;box-shadow:0 8px 25px rgba(36,74,49,.07);backdrop-filter:blur(12px)}
div.stButton>button {background:linear-gradient(120deg,#276749,#39875b);color:white;border:0;border-radius:14px;min-height:48px;font-weight:700;box-shadow:0 7px 16px rgba(39,103,73,.2);transition:transform .2s ease}
div.stButton>button:hover {background:linear-gradient(120deg,#1e563b,#2f754d);transform:translateY(-2px);color:white}
[data-testid="stFileUploader"] {background:rgba(255,255,255,.58);border:1px dashed #8ab69a;border-radius:18px;padding:10px}
.stAlert {border-radius:16px}
footer {visibility:hidden}
@media(max-width:600px){.pc-hero{padding:24px 20px}.pc-hero h1{font-size:2.1rem}.pc-leaf{font-size:26px}}
/* Gentle opening screen */
.pc-intro {position:fixed;inset:0;z-index:99999;display:flex;align-items:center;justify-content:center;flex-direction:column;background:linear-gradient(145deg,#f4ffe9,#d9f1d9 55%,#eff9e9);animation:introOut .9s ease 2.3s forwards;pointer-events:none}
.pc-intro-mark {font-size:56px;animation:introGrow 1.7s ease both}
.pc-intro-title {font-weight:800;letter-spacing:1px;color:#164c2b;font-size:1.35rem;margin-top:8px}
.pc-intro-sub {color:#5d8065;font-size:.82rem;margin-top:4px}
@keyframes introGrow {0%{transform:scale(.2) rotate(-35deg);opacity:0}55%{transform:scale(1.15) rotate(12deg);opacity:1}100%{transform:scale(1) rotate(0)}}
@keyframes introOut {to{opacity:0;visibility:hidden}}
/* Airborne leaves */
.pc-air-leaf {position:fixed;z-index:0;pointer-events:none;opacity:0;color:#56a84c;font-size:22px;animation:airDrift 12s linear infinite}
.pc-air-1{left:5%;top:30%;animation-delay:0s}.pc-air-2{right:7%;top:52%;animation-delay:3s}.pc-air-3{left:18%;bottom:12%;animation-delay:6s}
@keyframes airDrift {0%{transform:translate3d(-10px,35px,0) rotate(-35deg);opacity:0}15%{opacity:.35}80%{opacity:.25}100%{transform:translate3d(65px,-110px,0) rotate(55deg);opacity:0}}
/* Creeper-inspired navigation */
.pc-nav-wrap {position:relative;margin:18px 0 22px;padding:13px 14px 12px;border:1px solid rgba(106,160,105,.25);border-radius:18px;background:rgba(255,255,255,.62);box-shadow:0 8px 22px rgba(35,86,47,.06);overflow:hidden}
.pc-vine {height:3px;position:absolute;left:18px;right:18px;top:7px;border-radius:8px;background:linear-gradient(90deg,transparent,#75ae55,#347b43,#75ae55,transparent)}
.pc-vine:before,.pc-vine:after {content:"";position:absolute;width:18px;height:10px;top:-6px;background:#73b85b;border-radius:100% 0 100% 0;transform:rotate(-25deg)}
.pc-vine:before{left:22%}.pc-vine:after{right:22%;transform:scaleX(-1) rotate(-25deg)}
.pc-nav {display:flex;justify-content:center;gap:10px;flex-wrap:wrap;padding-top:4px}
.pc-nav a {text-decoration:none!important;color:#245b36!important;font-size:.83rem;font-weight:700;padding:7px 13px;border-radius:999px;background:#eaf5e7;border:1px solid #d5e9d1;transition:all .2s ease}
.pc-nav a:hover {background:#d8edcf;transform:translateY(-2px)}
/* Seed-to-plant analysis animation */
.pc-grow-card {display:flex;align-items:center;gap:15px;padding:15px 17px;margin:10px 0 15px;border-radius:18px;background:linear-gradient(110deg,#f0faed,#ffffff);border:1px solid #dcefd8;box-shadow:0 8px 22px rgba(40,90,50,.07)}
.pc-grow-visual {width:74px;height:74px;flex:0 0 74px;position:relative;border-radius:50%;background:#e2f2dc;display:flex;align-items:center;justify-content:center;overflow:hidden}
.pc-seed {position:absolute;font-size:23px;animation:seedHide 4s ease-in-out infinite}
.pc-sprout {position:absolute;font-size:33px;opacity:0;animation:sproutShow 4s ease-in-out infinite}
.pc-plant {position:absolute;font-size:42px;opacity:0;animation:plantShow 4s ease-in-out infinite}
.pc-grow-copy strong {display:block;color:#205536;font-size:.98rem}
.pc-grow-copy span {display:block;color:#69816d;font-size:.8rem;margin-top:3px}
.pc-grow-track {height:4px;background:#dcebd8;border-radius:9px;overflow:hidden;margin-top:9px}
.pc-grow-track i {display:block;height:100%;width:35%;border-radius:9px;background:linear-gradient(90deg,#77b85d,#277749);animation:growTrack 4s ease-in-out infinite}
@keyframes seedHide {0%,25%{opacity:1;transform:scale(1)}38%,100%{opacity:0;transform:scale(.55)}}
@keyframes sproutShow {0%,28%{opacity:0;transform:translateY(9px) scale(.7)}48%,62%{opacity:1;transform:translateY(0) scale(1)}75%,100%{opacity:0}}
@keyframes plantShow {0%,58%{opacity:0;transform:scale(.65)}78%,100%{opacity:1;transform:scale(1)}}
@keyframes growTrack {0%{width:5%}45%{width:48%}100%{width:100%}}
@media(prefers-reduced-motion:reduce){.pc-intro,.pc-intro-mark,.pc-air-leaf,.pc-seed,.pc-sprout,.pc-plant,.pc-grow-track i{animation:none!important}.pc-intro{display:none}}

</style>
""", unsafe_allow_html=True)

if not st.session_state.get("intro_shown", False):
    st.markdown("""
    <div class="pc-intro">
      <div class="pc-intro-mark">🌱</div>
      <div class="pc-intro-title">GREEN GUARD AI</div>
      <div class="pc-intro-sub">A little care. A greener world.</div>
    </div>
    """, unsafe_allow_html=True)
    st.session_state["intro_shown"] = True

st.markdown("""
<div class="pc-air-leaf pc-air-1">🍃</div>
<div class="pc-air-leaf pc-air-2">🌿</div>
<div class="pc-air-leaf pc-air-3">🍃</div>
""", unsafe_allow_html=True)

def get_secret_key():
    try:
        return st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        return ""

st.markdown("""
<div class="pc-hero">
  <div class="pc-kicker">NextGen Innovators presents</div>
  <h1>Green Guard AI 🌿</h1>
  <p>A little care, a healthier plant. Identify, understand and nurture your green friends.</p>
  <span class="pc-leaf leaf-a">🍃</span><span class="pc-leaf leaf-b">🌿</span><span class="pc-leaf leaf-c">🍃</span>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="pc-nav-wrap">
  <div class="pc-vine"></div>
  <nav class="pc-nav">
    <a href="#home">Home</a>
    <a href="#plant-upload">Plant check</a>
    <a href="#how-it-works">How it works</a>
    <a href="#plant-report">Care report</a>
  </nav>
</div>
<div id="home"></div>
""", unsafe_allow_html=True)
st.write("Upload a clear photo of a plant or leaf. Green Guard AI will help identify visible symptoms and suggest practical care steps.")
st.caption("English • Created by NextGen Innovators")
st.markdown('<div id="how-it-works"></div>', unsafe_allow_html=True)
st.caption("English • Created by NextGen Innovators")

api_key = get_secret_key()
if not api_key:
    api_key = st.text_input("Gemini API key", type="password", help="For local testing. For hosted deployment, set GEMINI_API_KEY in Streamlit Secrets.")

st.markdown('<div id="plant-upload"></div>', unsafe_allow_html=True)
photo = st.file_uploader("Choose a plant or leaf photo", type=["jpg", "jpeg", "png", "webp"])
prepared_image = None
image_error = None

if photo:
    try:
        # Some phone images may arrive with a few missing trailing bytes.
        # Decode and re-encode once before previewing or sending to Gemini.
        ImageFile.LOAD_TRUNCATED_IMAGES = True
        with Image.open(io.BytesIO(photo.getvalue())) as source_image:
            source_image.load()
            prepared_image = source_image.convert("RGB")
            prepared_image.thumbnail((1600, 1600))
        st.image(prepared_image, caption="Your uploaded plant photo", use_container_width=True)
    except Exception:
        image_error = "This image file could not be read completely. Please choose the photo again or upload a new JPG/PNG image."
        st.error(image_error)

    if st.button("🌱  Analyse my plant", use_container_width=True):
        if not api_key:
            st.error("Add a Gemini API key to enable image analysis.")
        elif prepared_image is None:
            st.error(image_error or "Please upload a valid plant photo.")
        else:
            prompt = """Act as a cautious horticulture assistant for home gardeners in Chennai, India. Analyse this image and return ONLY valid JSON with these keys:
plant_name, scientific_name, identification_confidence, health_status, visible_symptoms, possible_causes, likely_disease_or_pest, risk_level, recovery_plan, watering, sunlight, soil_and_drainage, prevention, expert_help, uncertainty.
Use plain English. Arrays for visible_symptoms, possible_causes, recovery_plan, prevention. Distinguish visible observations from possible explanations. If unclear, say so. Do not claim a definite disease from a photo alone. Consider overwatering, underwatering, heat/sun scorch, nutrient issues, pests and fungal/bacterial diseases. Give safe practical steps. Avoid chemical pesticides unless necessary; if mentioned, advise following product label and local rules. Tailor general advice to warm, humid Chennai conditions where relevant."""
            try:
                with st.spinner("🍃 Green Guard AI is checking your plant..."):
                    st.markdown("""
                    <div class="pc-grow-card">
                      <div class="pc-grow-visual">
                        <span class="pc-seed">🌰</span>
                        <span class="pc-sprout">🌱</span>
                        <span class="pc-plant">🪴</span>
                      </div>
                      <div class="pc-grow-copy">
                        <strong>Growing your plant health report</strong>
                        <span>Checking leaves · Finding symptoms · Preparing care tips</span>
                        <div class="pc-grow-track"><i></i></div>
                      </div>
                    </div>
                    """, unsafe_allow_html=True)
                    image_buffer = io.BytesIO()
                    prepared_image.save(image_buffer, format="JPEG", quality=88, optimize=True)
                    image_bytes = image_buffer.getvalue()
                    body = {
                        "contents": [{"parts": [
                            {"text": prompt},
                            {"inline_data": {
                                "mime_type": "image/jpeg",
                                "data": base64.b64encode(image_bytes).decode("ascii")
                            }}
                        ]}],
                        "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}
                    }
                    # Try the primary model first, then a lighter fallback if Google
                    # reports temporary service overload (503). Quota errors (429)
                    # are shown directly instead of repeatedly consuming requests.
                    model_names = ["gemini-3.6-flash", "gemini-3.5-flash-lite"]
                    response = None
                    used_model = None

                    for model_index, model_name in enumerate(model_names):
                        endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
                        for attempt in range(2):
                            response = requests.post(endpoint, params={"key": api_key}, json=body, timeout=120)
                            if response.status_code != 503 or attempt == 1:
                                break
                            retry_after = response.headers.get("Retry-After")
                            try:
                                wait_seconds = min(float(retry_after), 15) if retry_after else 3
                            except (TypeError, ValueError):
                                wait_seconds = 3
                            time.sleep(wait_seconds)

                        if response.status_code == 200:
                            used_model = model_name
                            break
                        # A 503 may be a temporary capacity issue; try the fallback.
                        # Do not switch models for 429, invalid-key or other errors.
                        if response.status_code != 503 or model_index == len(model_names) - 1:
                            break

                    if response is None:
                        st.error("The AI service did not return a response. Please try again.")
                    else:
                        try:
                            response.raise_for_status()
                        except requests.HTTPError:
                            try:
                                error_data = response.json().get("error", {})
                                error_message = error_data.get("message", response.text[:500])
                                error_status = error_data.get("status", "API_ERROR")
                            except ValueError:
                                error_message = response.text[:500]
                                error_status = "API_ERROR"

                            if response.status_code == 429:
                                st.error("Gemini usage limit reached (HTTP 429). " + str(error_message))
                                st.info("Check your project's active limits and usage in Google AI Studio → Rate limits. If the message says quota exceeded, wait for the reset or enable billing/upgrade the project's tier. A different model may have a separate quota, but this app will not switch models automatically for quota errors.")
                            elif response.status_code == 503:
                                st.error("Gemini is temporarily unavailable (HTTP 503) on both available models. Google’s service may be overloaded. Please wait and try again later.")
                                st.caption("The app tried its primary model and a lighter fallback model. If this continues, check Google’s Gemini API status.")
                            else:
                                st.error(f"Gemini API error {response.status_code} ({error_status}): {error_message}")
                        else:
                            result_text = response.json()["candidates"][0]["content"]["parts"][0]["text"]
                            st.session_state["plant_report"] = json.loads(result_text)
                            st.caption(f"Analysis model: {used_model}")
            except requests.RequestException as exc:
                st.error(f"Network error while contacting Gemini: {exc}")
            except Exception as exc:
                st.error(f"Analysis could not be completed: {exc}")

report = st.session_state.get("plant_report")
if report:
    st.markdown('<div id="plant-report"></div>', unsafe_allow_html=True)
    st.divider()
    st.markdown('<div class="pc-section">🌿 Your plant care report</div>', unsafe_allow_html=True)
    plant_name = html.escape(str(report.get("plant_name", "Not identified")))
    scientific = html.escape(str(report.get("scientific_name", "Not specified")))
    confidence = html.escape(str(report.get("identification_confidence", "Unclear")))
    status = html.escape(str(report.get("health_status", "Unclear")))
    risk = html.escape(str(report.get("risk_level", "Unclear")))
    disease = html.escape(str(report.get("likely_disease_or_pest", "Cannot determine")))
    st.markdown(f'<div class="pc-glass"><div class="pc-label">Plant identification</div><div class="pc-value">{plant_name}</div><i>{scientific}</i><div class="pc-chip">Confidence: {confidence}</div></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="pc-glass"><div class="pc-label">Health status</div><div class="pc-value">🩺 {status}</div><div class="pc-chip">Risk: {risk}</div></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="pc-glass"><div class="pc-label">Possible disease or pest</div><div class="pc-value">🔎 {disease}</div></div>', unsafe_allow_html=True)

    sections = [
        ("👀", "Visible symptoms", "visible_symptoms"),
        ("🧩", "Possible causes", "possible_causes"),
        ("🛟", "Recovery and treatment", "recovery_plan"),
        ("🛡️", "Prevention", "prevention")
    ]
    for icon, heading, key in sections:
        values = report.get(key, [])
        if not isinstance(values, list):
            values = [str(values)] if values else []
        items = "".join(f"<li>{html.escape(str(value))}</li>" for value in values) or "<li>No information available.</li>"
        st.markdown(f'<div class="pc-glass"><div class="pc-section">{icon} {heading}</div><ul>{items}</ul></div>', unsafe_allow_html=True)

    care_items = [
        ("💧 Watering", "watering"),
        ("☀️ Sunlight", "sunlight"),
        ("🪴 Soil and drainage", "soil_and_drainage"),
        ("🧑‍🌾 When to contact a plant expert", "expert_help")
    ]
    for heading, key in care_items:
        value = html.escape(str(report.get(key, "Not specified")))
        st.markdown(f'<div class="pc-glass"><div class="pc-label">{heading}</div><div style="color:#234a34;margin-top:7px">{value}</div></div>', unsafe_allow_html=True)

    if report.get("uncertainty"):
        st.info(str(report["uncertainty"]))
    st.warning("AI photo analysis is an initial guide, not a confirmed diagnosis. Similar problems can look alike. Check leaf undersides, stems, soil moisture and recent care changes. Consult a horticulture professional for valuable or rapidly declining plants.")

st.divider()
st.markdown("<div style='text-align:center;color:#54725c;font-weight:700'>Green Guard AI · by NextGen Innovators</div>", unsafe_allow_html=True)
st.caption("Photo analysis is sent to Google Gemini when you request a check. Do not upload personal or sensitive images. API usage may be subject to Google's quotas and pricing.")
