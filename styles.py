def load_css():
    return """
<style>

/* =====================================================
DESIGN TOKENS
===================================================== */

:root{
--accent:#3B82F6;
--accent-2:#8B5CF6;
--accent-3:#22C55E;
--warn:#FACC15;
--danger:#EF4444;
--bg-0:#05070B;
--bg-1:#0B1220;
--bg-2:#111827;
--ink:#FFFFFF;
--ink-dim:#9CA3AF;
--ink-faint:#7C8594;
--glass:rgba(255,255,255,.04);
--glass-border:rgba(255,255,255,.08);
--radius-lg:30px;
--radius-md:22px;
--radius-sm:14px;
--ease:cubic-bezier(.16,1,.3,1);
}

@media (prefers-reduced-motion:reduce){
*{
animation-duration:.001ms !important;
animation-iteration-count:1 !important;
transition-duration:.001ms !important;
}
}

/* =====================================================
FONTS
===================================================== */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@500;600;700&display=swap');

html,body,[class*="css"]{
font-family:'Inter',sans-serif;
}

/* =====================================================
TOP ACCENT BAR (brand signature)
===================================================== */

.top-accent-bar{
position:fixed;
top:0;
left:0;
right:0;
height:3px;
background:linear-gradient(90deg,#3B82F6,#8B5CF6,#22C55E,#3B82F6);
background-size:300% 100%;
animation:accent-flow 8s linear infinite;
z-index:999999;
}

@keyframes accent-flow{
0%{background-position:0% 0%;}
100%{background-position:300% 0%;}
}

/* =====================================================
BACKGROUND
===================================================== */

.stApp{
background:linear-gradient(180deg,#05070B 0%,#0B1220 40%,#111827 100%);
color:white;
}

/* =====================================================
HIDE STREAMLIT CHROME
===================================================== */

#MainMenu{visibility:hidden;}
header{visibility:hidden;}
footer{visibility:hidden;}

/* =====================================================
APPLE HERO
===================================================== */

.apple-hero{
padding-top:80px;
padding-bottom:20px;
text-align:center;
animation:fade .8s var(--ease);
}

.apple-hero h1{
font-family:'Space Grotesk','Inter',sans-serif;
font-size:74px;
font-weight:700;
letter-spacing:-2.5px;
margin-bottom:20px;
color:white;
background:linear-gradient(135deg,#FFFFFF 40%,#B9C4D8 100%);
-webkit-background-clip:text;
background-clip:text;
-webkit-text-fill-color:transparent;
}

.apple-hero p{
font-size:20px;
line-height:1.8;
max-width:720px;
margin:auto;
color:#B6BCC8;
font-weight:400;
}

.apple-hero .accent-word{
background:linear-gradient(135deg,#60A5FA,#A78BFA);
-webkit-background-clip:text;
background-clip:text;
-webkit-text-fill-color:transparent;
font-weight:700;
}

/* =====================================================
BADGE
===================================================== */

.hero-badge{
display:inline-block;
padding:10px 22px;
border-radius:999px;
margin-bottom:30px;
background:rgba(255,255,255,.06);
border:1px solid rgba(255,255,255,.1);
backdrop-filter:blur(30px);
font-size:13px;
font-weight:600;
letter-spacing:.3px;
color:white;
animation:fade 1s var(--ease);
}

.hero-badge .dot{
display:inline-block;
width:7px;
height:7px;
border-radius:999px;
background:var(--accent-3);
margin-right:8px;
box-shadow:0 0 0 3px rgba(34,197,94,.2);
animation:pulse-dot 2s ease infinite;
}

@keyframes pulse-dot{
0%,100%{opacity:1;}
50%{opacity:.4;}
}

/* =====================================================
BUTTON (secondary / default)
===================================================== */

.stButton>button{
height:56px;
border-radius:999px;
background:rgba(255,255,255,.06);
color:white;
font-size:16px;
font-weight:600;
border:1px solid rgba(255,255,255,.14);
transition:.35s var(--ease);
padding-left:36px;
padding-right:36px;
backdrop-filter:blur(20px);
}

.stButton>button:hover{
transform:translateY(-3px);
border-color:rgba(255,255,255,.3);
background:rgba(255,255,255,.1);
box-shadow:0px 16px 32px rgba(0,0,0,.35);
}

.stButton>button:active{
transform:translateY(-1px);
}

.stButton>button:focus-visible{
outline:3px solid #3B82F6;
outline-offset:2px;
}

/* =====================================================
PRIMARY BUTTON -- signature gradient + shine sweep
===================================================== */

.stButton>button[kind="primary"],
.stButton>button[data-testid="stBaseButton-primary"],
.stButton>button[data-testid="baseButton-primary"]{
height:58px;
border-radius:999px;
border:none;
background:linear-gradient(135deg,#3B82F6 0%,#6366F1 55%,#8B5CF6 100%);
background-size:200% 200%;
color:white;
font-size:17px;
font-weight:700;
padding-left:40px;
padding-right:40px;
position:relative;
overflow:hidden;
isolation:isolate;
box-shadow:0 14px 34px rgba(59,130,246,.32);
transition:transform .35s var(--ease),box-shadow .35s var(--ease),background-position .6s ease;
}

.stButton>button[kind="primary"]::before,
.stButton>button[data-testid="stBaseButton-primary"]::before,
.stButton>button[data-testid="baseButton-primary"]::before{
content:"";
position:absolute;
top:0;
left:-60%;
width:40%;
height:100%;
background:linear-gradient(120deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.35) 50%,rgba(255,255,255,0) 100%);
transform:skewX(-20deg);
transition:left .7s var(--ease);
z-index:1;
}

.stButton>button[kind="primary"]:hover,
.stButton>button[data-testid="stBaseButton-primary"]:hover,
.stButton>button[data-testid="baseButton-primary"]:hover{
transform:translateY(-4px) scale(1.015);
background-position:100% 50%;
box-shadow:0 22px 46px rgba(99,102,241,.45);
color:white;
}

.stButton>button[kind="primary"]:hover::before,
.stButton>button[data-testid="stBaseButton-primary"]:hover::before,
.stButton>button[data-testid="baseButton-primary"]:hover::before{
left:130%;
}

.stButton>button[kind="primary"]:active,
.stButton>button[data-testid="stBaseButton-primary"]:active,
.stButton>button[data-testid="baseButton-primary"]:active{
transform:translateY(-1px) scale(1);
}

/* =====================================================
CTA ANCHOR BUTTON (looks like the primary button, is a real link)
===================================================== */

.cta-anchor-btn{
display:flex;
align-items:center;
justify-content:center;
gap:10px;
height:58px;
border-radius:999px;
font-size:17px;
font-weight:700;
text-decoration:none;
padding:0 40px;
width:100%;
box-sizing:border-box;
scroll-behavior:smooth;
position:relative;
overflow:hidden;
isolation:isolate;
transition:transform .35s var(--ease),box-shadow .35s var(--ease),background-position .6s ease;
}

.cta-anchor-btn.primary{
border:none;
background:linear-gradient(135deg,#3B82F6 0%,#6366F1 55%,#8B5CF6 100%);
background-size:200% 200%;
color:white;
box-shadow:0 14px 34px rgba(59,130,246,.32);
}

.cta-anchor-btn.primary::before{
content:"";
position:absolute;
top:0;
left:-60%;
width:40%;
height:100%;
background:linear-gradient(120deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.35) 50%,rgba(255,255,255,0) 100%);
transform:skewX(-20deg);
transition:left .7s var(--ease);
}

.cta-anchor-btn.primary:hover{
transform:translateY(-4px) scale(1.015);
background-position:100% 50%;
box-shadow:0 22px 46px rgba(99,102,241,.45);
color:white;
}

.cta-anchor-btn.primary:hover::before{
left:130%;
}

.cta-anchor-btn.primary:active{
transform:translateY(-1px) scale(1);
}

.cta-anchor-btn.primary .cta-icon{
display:inline-block;
transition:transform .35s var(--ease);
}

.cta-anchor-btn.primary:hover .cta-icon{
transform:translateY(-2px) rotate(-6deg) scale(1.1);
}

.cta-anchor-btn:focus-visible{
outline:3px solid #93C5FD;
outline-offset:2px;
}

/* =====================================================
GLASS CARD
===================================================== */

.glass{
background:rgba(255,255,255,.04);
backdrop-filter:blur(25px);
border-radius:28px;
padding:28px;
border:1px solid rgba(255,255,255,.08);
transition:.35s var(--ease);
}

.glass:hover{
transform:translateY(-8px);
background:rgba(255,255,255,.06);
box-shadow:0px 30px 60px rgba(0,0,0,.4);
}

/* =====================================================
LABELS
===================================================== */

.label{
font-size:13px;
letter-spacing:1px;
text-transform:uppercase;
color:#9CA3AF;
margin-bottom:8px;
}

.eyebrow{
display:inline-flex;
align-items:center;
gap:8px;
font-size:12px;
font-weight:700;
letter-spacing:1.6px;
text-transform:uppercase;
color:#93C5FD;
margin-bottom:10px;
}

.eyebrow::before{
content:"";
width:16px;
height:2px;
border-radius:2px;
background:linear-gradient(90deg,#3B82F6,#8B5CF6);
}

/* =====================================================
GRADIENT DIVIDER
===================================================== */

.grad-divider{
height:1px;
border:none;
margin:34px 0;
background:linear-gradient(90deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.18) 50%,rgba(255,255,255,0) 100%);
}

/* =====================================================
METRIC
===================================================== */

.metric{
font-size:42px;
font-weight:800;
color:white;
}

/* =====================================================
PREDICTION CARD
===================================================== */

.prediction{
background:linear-gradient(135deg,#1D4ED8,#2563EB,#3B82F6);
padding:45px;
border-radius:30px;
color:white;
text-align:center;
box-shadow:0px 25px 60px rgba(59,130,246,.35);
}

.prediction h1{
font-size:70px;
margin:0;
}

.prediction h3{
font-weight:500;
}

/* =====================================================
INPUTS
===================================================== */

.stNumberInput input{
background:#15161B;
color:white;
border-radius:16px;
border:1px solid rgba(255,255,255,.08);
padding:12px;
transition:border-color .25s var(--ease),box-shadow .25s var(--ease);
}

.stNumberInput input:focus{
border-color:#3B82F6;
box-shadow:0 0 0 3px rgba(59,130,246,.18);
}

div[data-baseweb="select"]{
border-radius:16px;
}

div[data-baseweb="select"]>div{
transition:border-color .25s var(--ease),box-shadow .25s var(--ease);
}

div[data-baseweb="select"]:focus-within>div{
border-color:#3B82F6 !important;
box-shadow:0 0 0 3px rgba(59,130,246,.18);
}

/* =====================================================
METRIC CONTAINER
===================================================== */

div[data-testid="metric-container"]{
background:rgba(255,255,255,.04);
padding:20px;
border-radius:22px;
border:1px solid rgba(255,255,255,.08);
transition:.3s var(--ease);
}

div[data-testid="metric-container"]:hover{
background:rgba(255,255,255,.06);
border-color:rgba(255,255,255,.16);
}

/* =====================================================
SIDEBAR
===================================================== */

section[data-testid="stSidebar"]{
background:#09090B;
border-right:1px solid rgba(255,255,255,.08);
}

section[data-testid="stSidebar"] *{
color:white;
}

.sidebar-brand{
display:flex;
align-items:center;
gap:12px;
padding:4px 0 2px 0;
}

.sidebar-brand-mark{
width:38px;
height:38px;
border-radius:12px;
display:flex;
align-items:center;
justify-content:center;
font-size:19px;
background:linear-gradient(135deg,#3B82F6,#8B5CF6);
box-shadow:0 6px 18px rgba(59,130,246,.35);
flex-shrink:0;
}

.sidebar-brand-name{
font-size:19px;
font-weight:800;
letter-spacing:-.3px;
color:white;
line-height:1.15;
}

.sidebar-brand-tag{
font-size:12px;
color:#8890A0;
margin-top:1px;
}

/* =====================================================
DIVIDER
===================================================== */

hr{
border-color:rgba(255,255,255,.08);
}

/* =====================================================
SCROLLBAR
===================================================== */

::-webkit-scrollbar{
width:8px;
}

::-webkit-scrollbar-thumb{
background:#3B82F6;
border-radius:999px;
}

/* =====================================================
FOOTER
===================================================== */

.footer{
text-align:center;
padding:60px 20px 40px 20px;
color:#7C8594;
}

.footer-credit{
font-size:14px;
color:#B6BCC8;
font-weight:600;
margin-bottom:6px;
}

.footer-credit .name{
background:linear-gradient(135deg,#60A5FA,#A78BFA);
-webkit-background-clip:text;
background-clip:text;
-webkit-text-fill-color:transparent;
font-weight:700;
}

.footer-tech{
font-size:13px;
color:#7C8594;
}

.footer-copy{
font-size:12px;
color:#5B6270;
margin-top:14px;
}

.footer-stack{
font-size:13px;
color:#7C8594;
}

.footer-copyright{
font-size:12px;
color:#5B6270;
margin-top:14px;
}

/* =====================================================
ANIMATION
===================================================== */

@keyframes fade{
from{opacity:0;transform:translateY(24px);}
to{opacity:1;transform:translateY(0);}
}

/* =====================================================
APPLE KPI CARDS
===================================================== */

.apple-card{
background:rgba(255,255,255,.04);
backdrop-filter:blur(30px);
border:1px solid rgba(255,255,255,.08);
border-radius:30px;
padding:28px;
min-height:210px;
transition:.35s var(--ease);
display:flex;
flex-direction:column;
justify-content:center;
align-items:flex-start;
position:relative;
overflow:hidden;
}

.apple-card:hover{
transform:translateY(-10px);
box-shadow:0 30px 60px rgba(0,0,0,.35);
background:rgba(255,255,255,.06);
border-color:rgba(255,255,255,.16);
}

.apple-icon{
font-size:34px;
margin-bottom:18px;
}

.apple-title{
font-size:14px;
text-transform:uppercase;
letter-spacing:1px;
color:#9CA3AF;
margin-bottom:12px;
}

.apple-value{
font-size:34px;
font-weight:800;
color:white;
}

.apple-subtitle{
margin-top:10px;
font-size:15px;
color:#A1A1AA;
}

/* ===========================================
APPLE PREDICTION
=========================================== */

.apple-prediction{
padding:60px;
border-radius:35px;
background:linear-gradient(135deg,#2563EB,#1D4ED8,#3B82F6);
box-shadow:0px 30px 70px rgba(37,99,235,.35);
position:relative;
overflow:hidden;
}

.apple-prediction::after{
content:"";
position:absolute;
top:-40%;
right:-20%;
width:60%;
height:180%;
background:radial-gradient(circle,rgba(255,255,255,.12),transparent 70%);
pointer-events:none;
}

.prediction-label{
font-size:16px;
letter-spacing:1px;
text-transform:uppercase;
color:#D1D5DB;
}

.prediction-price{
font-size:76px;
font-weight:800;
margin-top:20px;
color:white;
}

.prediction-small{
font-size:18px;
margin-top:15px;
color:#E5E7EB;
}

.apple-side-card{
background:rgba(255,255,255,.05);
padding:35px;
border-radius:30px;
border:1px solid rgba(255,255,255,.08);
height:100%;
backdrop-filter:blur(30px);
}

.apple-side-card h1{
font-size:48px;
margin:10px 0;
}

.apple-side-card h2{
font-size:38px;
margin:10px 0;
}

.apple-side-card h3{
color:#9CA3AF;
font-weight:500;
}

/* =====================================================
COMPACT PAGE HEADER (non-landing pages)
===================================================== */

.page-header{
padding:10px 0 26px 0;
animation:fade .6s var(--ease);
}

.page-header-title{
font-family:'Space Grotesk','Inter',sans-serif;
font-size:36px;
font-weight:700;
letter-spacing:-1px;
color:white;
}

.page-header-subtitle{
font-size:16px;
color:#9CA3AF;
margin-top:6px;
}

/* =====================================================
EMPTY STATE
===================================================== */

.empty-state{
text-align:center;
padding:70px 30px;
border-radius:30px;
background:rgba(255,255,255,.03);
border:1px dashed rgba(255,255,255,.14);
}

.empty-state-icon{
font-size:46px;
margin-bottom:18px;
}

.empty-state-title{
font-size:22px;
font-weight:700;
color:white;
margin-bottom:8px;
}

.empty-state-subtitle{
font-size:15px;
color:#9CA3AF;
max-width:460px;
margin:0 auto;
}

/* =====================================================
ABOUT / TEAM PAGE
===================================================== */

.about-card{
background:rgba(255,255,255,.04);
backdrop-filter:blur(25px);
border:1px solid rgba(255,255,255,.08);
border-radius:28px;
padding:32px;
height:100%;
transition:.35s var(--ease);
}

.about-card:hover{
transform:translateY(-6px);
border-color:rgba(255,255,255,.16);
box-shadow:0 24px 48px rgba(0,0,0,.35);
}

.about-card h3{
font-size:19px;
font-weight:700;
margin-bottom:14px;
color:white;
}

.about-card p, .about-card li{
color:#B6BCC8;
font-size:15px;
line-height:1.7;
}

.pill-row{
display:flex;
flex-wrap:wrap;
gap:10px;
}

.pill{
padding:8px 16px;
border-radius:999px;
font-size:13px;
font-weight:600;
background:rgba(255,255,255,.05);
border:1px solid rgba(255,255,255,.1);
color:#D1D5DB;
transition:.25s var(--ease);
}

.pill:hover{
background:rgba(59,130,246,.14);
border-color:rgba(59,130,246,.4);
color:white;
transform:translateY(-2px);
}

.pill.model-pill.best{
background:rgba(34,197,94,.12);
border-color:rgba(34,197,94,.4);
color:#86EFAC;
}

.feature-grid{
display:grid;
grid-template-columns:repeat(auto-fit,minmax(160px,1fr));
gap:12px;
}

.feature-chip{
display:flex;
align-items:center;
gap:10px;
padding:14px 16px;
border-radius:16px;
background:rgba(255,255,255,.03);
border:1px solid rgba(255,255,255,.07);
font-size:14px;
color:#D1D5DB;
transition:.25s var(--ease);
}

.feature-chip:hover{
background:rgba(255,255,255,.06);
border-color:rgba(255,255,255,.14);
transform:translateX(4px);
}

.team-card{
background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.02));
border:1px solid rgba(255,255,255,.08);
border-radius:28px;
padding:32px;
text-align:center;
transition:.35s var(--ease);
height:100%;
}

.team-card:hover{
transform:translateY(-8px);
border-color:rgba(139,92,246,.4);
box-shadow:0 30px 60px rgba(0,0,0,.4);
}

.team-avatar{
width:76px;
height:76px;
border-radius:50%;
margin:0 auto 18px auto;
display:flex;
align-items:center;
justify-content:center;
font-size:26px;
font-weight:800;
color:white;
background:linear-gradient(135deg,#3B82F6,#8B5CF6);
box-shadow:0 10px 26px rgba(99,102,241,.4);
}

.team-name{
font-size:19px;
font-weight:700;
color:white;
margin-bottom:4px;
}

.team-role{
font-size:13px;
font-weight:600;
letter-spacing:.5px;
text-transform:uppercase;
color:#93C5FD;
margin-bottom:14px;
}

.team-desc{
font-size:14px;
color:#9CA3AF;
line-height:1.7;
}

/* Aliases used by the About page markup */

.section-label{
display:inline-flex;
align-items:center;
gap:8px;
font-size:13px;
font-weight:700;
letter-spacing:1.2px;
text-transform:uppercase;
color:#93C5FD;
margin-bottom:16px;
}

.dev-card{
background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,.02));
border:1px solid rgba(255,255,255,.08);
border-radius:24px;
padding:28px;
text-align:center;
transition:.35s var(--ease);
}

.dev-card:hover{
transform:translateY(-8px);
border-color:rgba(139,92,246,.4);
box-shadow:0 26px 54px rgba(0,0,0,.4);
}

.dev-avatar{
width:68px;
height:68px;
border-radius:50%;
margin:0 auto 16px auto;
display:flex;
align-items:center;
justify-content:center;
font-size:22px;
font-weight:800;
color:white;
background:linear-gradient(135deg,#3B82F6,#8B5CF6);
box-shadow:0 10px 24px rgba(99,102,241,.4);
}

.dev-name{
font-size:18px;
font-weight:700;
color:white;
margin-bottom:4px;
}

.dev-role{
font-size:13px;
font-weight:600;
letter-spacing:.5px;
text-transform:uppercase;
color:#93C5FD;
}

/* =====================================================
SMOOTH SCROLL + FORM ANCHOR OFFSET
===================================================== */

html{
scroll-behavior:smooth;
}

#prediction-form{
scroll-margin-top:30px;
}

/* =====================================================
OPTION MENU (SIDEBAR NAV) DARK THEME OVERRIDE
===================================================== */

section[data-testid="stSidebar"] nav[role="navigation"]{
background:transparent !important;
}

section[data-testid="stSidebar"] div[data-testid="stVerticalBlock"]{
gap:.4rem;
}

/* =====================================================
RESPONSIVE
===================================================== */

@media (max-width:900px){
.apple-hero h1{font-size:44px;}
.apple-hero p{font-size:17px;}
.prediction-price{font-size:52px;}
.apple-prediction{padding:32px;}
}

</style>
"""
