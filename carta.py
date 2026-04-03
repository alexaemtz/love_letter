import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Una Carta Para Ti 💌", page_icon="💌", layout="centered")

# ── Inyección de CSS + fuentes + partículas via components.html ─────────────
components.html("""
<!DOCTYPE html>
<html>
<head>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400;1,600&family=Dancing+Script:wght@500;700&display=swap" rel="stylesheet">
<style>
  body { margin: 0; background: transparent; }
</style>
<script>
// Inyectar estilos en el documento padre (Streamlit)
(function injectStyles() {
  const css = `
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400;1,600&family=Dancing+Script:wght@500;700&display=swap');

    [data-testid="stAppViewContainer"] {
      background: radial-gradient(ellipse at 50% 30%, #3d0a0a 0%, #1a0505 45%, #0d0303 100%) !important;
      min-height: 100vh;
    }
    [data-testid="stHeader"] { display: none !important; }
    [data-testid="stToolbar"] { display: none !important; }
    footer { visibility: hidden !important; }
    #MainMenu { visibility: hidden !important; }
    .block-container {
      padding: 2rem 1rem 2rem !important;
      max-width: 700px !important;
      margin: 0 auto !important;
    }

    /* Partículas */
    .particles-container {
      position: fixed; inset: 0;
      pointer-events: none; z-index: 0; overflow: hidden;
    }
    .particle {
      position: absolute; bottom: -40px; opacity: 0;
      animation: floatUp linear infinite;
      filter: drop-shadow(0 0 5px rgba(220,80,80,0.6));
    }
    @keyframes floatUp {
      0%   { transform: translateY(0) rotate(0deg) scale(1); opacity: 0; }
      8%   { opacity: 0.8; }
      90%  { opacity: 0.3; }
      100% { transform: translateY(-105vh) rotate(400deg) scale(0.4); opacity: 0; }
    }

    /* Título */
    .main-title {
      font-family: 'Dancing Script', cursive !important;
      font-size: 3rem; font-weight: 700;
      text-align: center; color: #e8b870;
      margin-bottom: 0.2rem;
      animation: titleGlow 3s ease-in-out infinite;
    }
    @keyframes titleGlow {
      0%,100% { text-shadow: 0 0 20px rgba(232,184,112,0.3); }
      50%      { text-shadow: 0 0 45px rgba(232,184,112,0.8); }
    }
    .subtitle {
      font-family: 'Cormorant Garamond', serif !important;
      font-style: italic; font-size: 1.1rem;
      text-align: center; color: rgba(240,200,160,0.55);
      margin-bottom: 2rem;
    }

    /* Sobre */
    .envelope-scene {
      display: flex; flex-direction: column; align-items: center;
      margin: 1.5rem auto; user-select: none;
    }
    .envelope-body {
      width: 280px; height: 178px;
      background: linear-gradient(160deg, #fef3e2 0%, #fddbb4 100%);
      border-radius: 6px;
      box-shadow: 0 28px 70px rgba(0,0,0,0.6), 0 0 0 1px rgba(201,168,76,0.3);
      position: relative; overflow: hidden;
      transition: transform 0.4s ease, box-shadow 0.4s ease;
    }
    .envelope-body:hover {
      transform: translateY(-6px) scale(1.03);
      box-shadow: 0 40px 100px rgba(0,0,0,0.7), 0 0 0 2px rgba(201,168,76,0.5);
    }
    .envelope-flap {
      position: absolute; top: 0; left: 0; right: 0; height: 100px;
      background: linear-gradient(170deg, #f5d5a0 0%, #e8b870 100%);
      clip-path: polygon(0 0, 100% 0, 50% 65%);
      transition: transform 0.7s ease; transform-origin: top center;
    }
    .envelope-body:hover .envelope-flap { transform: rotateX(-145deg); }
    .envelope-seal {
      position: absolute; top: 50%; left: 50%;
      transform: translate(-50%, -50%);
      font-size: 2.2rem; z-index: 2;
      filter: drop-shadow(0 2px 8px rgba(192,57,43,0.8));
      animation: pulse 2s ease-in-out infinite;
    }
    @keyframes pulse {
      0%,100% { transform: translate(-50%,-50%) scale(1); }
      50%      { transform: translate(-50%,-50%) scale(1.15); }
    }
    .envelope-hint {
      margin-top: 0.9rem;
      font-family: 'Dancing Script', cursive;
      font-size: 1.1rem; color: rgba(240,200,160,0.7);
      animation: fadeHint 3s ease-in-out infinite;
    }
    @keyframes fadeHint { 0%,100%{opacity:0.45;} 50%{opacity:1;} }

    /* Carta */
    .letter-wrapper { animation: unfold 0.8s cubic-bezier(0.22,1,0.36,1) both; }
    @keyframes unfold {
      from { opacity:0; transform: translateY(40px) scale(0.93); }
      to   { opacity:1; transform: translateY(0) scale(1); }
    }
    .letter-card {
      background: linear-gradient(175deg, #fefaf2 0%, #fef4e4 50%, #fdebd0 100%);
      border-radius: 3px; padding: 3rem 3.5rem;
      box-shadow: 0 40px 100px rgba(0,0,0,0.55),
                  0 0 0 1px rgba(201,168,76,0.25),
                  inset 0 1px 0 rgba(255,255,255,0.8);
      position: relative;
      font-family: 'Cormorant Garamond', serif;
      color: #2c1810; line-height: 1.9;
    }
    .letter-card::before {
      content: ''; position: absolute; inset: 0; pointer-events: none;
      background-image: repeating-linear-gradient(
        0deg, transparent, transparent 28px,
        rgba(180,140,90,0.07) 28px, rgba(180,140,90,0.07) 29px
      );
    }
    .letter-card::after {
      content: ''; position: absolute; inset: 12px; pointer-events: none;
      border: 1px solid rgba(201,168,76,0.28); border-radius: 2px;
    }
    .corner { position: absolute; font-size: 1.5rem; opacity: 0.22; line-height: 1; }
    .corner-tl { top:18px; left:18px; }
    .corner-tr { top:18px; right:18px; transform: scaleX(-1); }
    .corner-bl { bottom:18px; left:18px; transform: scaleY(-1); }
    .corner-br { bottom:18px; right:18px; transform: scale(-1,-1); }

    .letter-date {
      font-family: 'Dancing Script', cursive; font-size: 1rem;
      color: #8b5e3c; text-align: right; margin-bottom: 1.8rem; opacity: 0.75;
      animation: fadeSlide 0.6s 0.2s both;
    }
    .letter-salutation {
      font-family: 'Dancing Script', cursive; font-size: 2rem; font-weight: 700;
      color: #c0392b; margin-bottom: 1.3rem;
      animation: fadeSlide 0.6s 0.5s both;
    }
    .letter-p {
      font-size: 1.12rem; font-weight: 300; color: #3a1f12;
      margin-bottom: 1.1rem; text-align: justify; text-indent: 2em;
    }
    .letter-p-1 { animation: fadeSlide 0.7s 0.8s both; }
    .letter-p-2 { animation: fadeSlide 0.7s 1.1s both; }
    .letter-p-3 { animation: fadeSlide 0.7s 1.4s both; }
    .letter-p-4 { animation: fadeSlide 0.7s 1.7s both; }
    .letter-closing {
      font-family: 'Dancing Script', cursive; font-size: 1.5rem;
      color: #8b3a2a; margin-top: 2rem;
      animation: fadeSlide 0.7s 2.0s both;
    }
    .letter-signature {
      font-family: 'Dancing Script', cursive; font-size: 2.4rem; font-weight: 700;
      color: #c0392b; margin-top: 0.2rem;
      animation: fadeSlide 0.8s 2.3s both, sigAppear 1.2s 2.3s ease both;
    }
    @keyframes sigAppear {
      from { letter-spacing: -0.15em; opacity: 0; }
      to   { letter-spacing: normal; opacity: 1; }
    }
    .hearts-row {
      text-align: center; font-size: 1.4rem; margin-top: 1.5rem;
      letter-spacing: 0.4em;
      filter: drop-shadow(0 0 6px rgba(192,57,43,0.5));
      animation: fadeSlide 0.8s 2.6s both;
    }
    @keyframes fadeSlide {
      from { opacity:0; transform: translateY(16px); }
      to   { opacity:1; transform: translateY(0); }
    }

    /* Botones */
    .stButton { display: flex !important; justify-content: center !important; }
    .stButton > button {
      background: linear-gradient(135deg, #8b1a1a, #c0392b) !important;
      color: #fef3e2 !important; border: none !important;
      font-family: 'Dancing Script', cursive !important;
      font-size: 1.3rem !important; padding: 0.55rem 2.4rem !important;
      border-radius: 50px !important;
      box-shadow: 0 8px 25px rgba(192,57,43,0.45) !important;
      transition: all 0.3s ease !important;
    }
    .stButton > button:hover {
      transform: translateY(-3px) !important;
      box-shadow: 0 14px 35px rgba(192,57,43,0.6) !important;
      background: linear-gradient(135deg, #a52020, #e74c3c) !important;
    }
  `;

  // Insertar en el documento padre
  const styleEl = window.parent.document.createElement('style');
  styleEl.textContent = css;
  window.parent.document.head.appendChild(styleEl);

  // Crear partículas en el documento padre
  const existing = window.parent.document.getElementById('romantic-particles');
  if (!existing) {
    const container = window.parent.document.createElement('div');
    container.id = 'romantic-particles';
    container.className = 'particles-container';
    const emojis = ['❤️','🌹','💕','✨','🌸','💖','🥀','💗'];
    for (let i = 0; i < 26; i++) {
      const p = window.parent.document.createElement('div');
      p.className = 'particle';
      p.textContent = emojis[Math.floor(Math.random() * emojis.length)];
      p.style.left = Math.random() * 100 + 'vw';
      p.style.fontSize = (0.7 + Math.random() * 1.1) + 'rem';
      p.style.animationDuration = (8 + Math.random() * 14) + 's';
      p.style.animationDelay = (Math.random() * 14) + 's';
      container.appendChild(p);
    }
    window.parent.document.body.appendChild(container);
  }
})();
</script>
</head>
<body></body>
</html>
""", height=0)

# ── Estado ──────────────────────────────────────────────────────────────────
if "open_letter" not in st.session_state:
    st.session_state.open_letter = False

# ── Título ──────────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">💌 Una Carta Para Ti</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Una palabra tuya ilumina todos mis días</div>', unsafe_allow_html=True)

# ── Sobre ───────────────────────────────────────────────────────────────────
if not st.session_state.open_letter:
    st.markdown(
        '<div class="envelope-scene">'
        '<div class="envelope-body">'
        '<div class="envelope-flap"></div>'
        '<div class="envelope-seal">💌</div>'
        '</div>'
        '<div class="envelope-hint">Haz clic para abrir…</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    _, col, _ = st.columns([1, 1, 1])
    with col:
        if st.button("✉️  Abrir la carta", use_container_width=True):
            st.session_state.open_letter = True
            st.rerun()

# ── Carta ───────────────────────────────────────────────────────────────────
else:
    st.markdown(
        '<div class="letter-wrapper">'
        '<div class="letter-card">'
        '<div class="corner corner-tl">❧</div>'
        '<div class="corner corner-tr">❧</div>'
        '<div class="corner corner-bl">❧</div>'
        '<div class="corner corner-br">❧</div>'
        '<div class="letter-date">2 de abril, 2026</div>'
        '<div class="letter-salutation">Mi amor,</div>'
        '<p class="letter-p letter-p-1">'
        'El amor no siempre es sencillo de definir, eso lo tengo más que claro, aunque '
        'creo también que no es la primera vez que te lo digo, pero no es porque intente causar lástima.'
        'Tampoco es porque quiero parecer disco rayado diciendo lo mismo una y otra vez.'
        '</p>'
        '<p class="letter-p letter-p-2">'
        'Lo que ocurre es que quiero que entiendas la gravedad de lo que has provocado en mí a lo largo de los años. '
        'Antes de ti, jamás me imaginaba haciendo cosas así por nadie, porque ninguna persona despertaba tal interés en mí. '
        'Tampoco me imaginaba deseando compartir mi vida con alguien eternamente, porque eso para mí parecía imposible.'
        '¿Y cómo no iba a serlo, si jamás tuve un ejemplo de ello?'
        'Sin embargo, henos aquí, después de muchísimos años juntas -más todos los que faltan-. '
        '</p>'
        '<p class="letter-p letter-p-3">'
        'Estoy loca e irrevocablemente enamorada de ti. Completa y totalmente. Sin ningún ápice que sobre de mi ser, '
        'porque ahora todo te pertenece a ti. Todo lo que soy, lo que seré, lo que fui. Absolutamente todo, sin reparos y sin excusas. '
        '</p>'
        '<p class="letter-p letter-p-4">'
        'Jamás me cansaré de repetirte que te amo. Te amo infinitamente, te amo en los buenos días, en los malos días y, en los peores días, te amo inifitamente más. '
        'Gracias por existir, por seguir amándome y por dejarme amarte. '
        '<em> ¡Feliz cumpleaños, mi amor!</em>'
        '</p>'
        '<div class="letter-closing">Te amo, vida mía,</div>'
        '<div class="letter-signature">Tu Ale✦</div>'
        '<div class="hearts-row">❤️ 🌹 💕 🌹 ❤️</div>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 1, 1])
    with col2:
        if st.button("💌  Cerrar la carta", use_container_width=True):
            st.session_state.open_letter = False
            st.rerun()
