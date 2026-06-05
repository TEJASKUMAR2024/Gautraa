import streamlit as st
import streamlit.components.v1 as components
import base64, os
import requests
import random
import string

def generate_otp():
    return ''.join(random.choices(string.digits, k=6))

def serve_brochure():
    file_path = os.path.join(current_dir, "gautraa_broucher.pdf")
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            st.download_button("✅ Download Brochure", f, "Gautraa_Brochure.pdf", "application/pdf", key="final_dl_btn")
    else:
        st.error("Brochure file not found.")

st.set_page_config(page_title="Gautraa by Nature's Cluster", page_icon="", layout="wide")

# --- HELPER FUNCTIONS ---
# Looks for images in the exact folder where this script is located (pages/gautraa)
current_dir = os.path.dirname(__file__)  

def b64(filename):
    path = os.path.join(current_dir, filename)
    try:
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except Exception as e:
        return ""


# --- DATA LOADING ---

logo_b64 = b64("logo.jpeg")
hero_b64 = b64("hero.mp4")
qr_b64 = b64("qr_code.png")

# --- NEW: GALLERY LOADING ---
gallery_folder = os.path.join(current_dir, "gautraa_gallery")
gallery_html = ""
if os.path.exists(gallery_folder):
    imgs = []
    for f in sorted(os.listdir(gallery_folder)):
        if f.lower().endswith((".jpg", ".jpeg", ".png")):
            # Load image from the gautraa_gallery folder
            b64_img = b64(f"gautraa_gallery/{f}") 
            imgs.append(f'''
                <div class="gallery-slide">
                    <img src="data:image/jpeg;base64,{b64_img}" alt="Gautraa Gallery Image">
                </div>
            ''')
    gallery_html = "".join(imgs)
else:
    gallery_html = "<p style='color: var(--gold);'>Please create a 'gautraa_gallery' folder and add images.</p>" 
    
    
# --- MODULAR COMPONENTS ---
CSS_STYLES = """
::-webkit-scrollbar {
    display: none;
}

@import url('https://fonts.googleapis.com/css2?family=Cabin:ital,wght@0,400;0,600;1,400&family=Lora:ital,wght@0,400;0,600;0,700;1,400&display=swap');

body {
    margin: 0;
    width: 100%;
    font-family: 'MMC', sans-serif;
    background: #FDFBF7; 
}

/* GAUTRAA THEME COLORS */
:root {
    --dark-brown: #2D1B12;
    --gold: #C5A059;
    --light-gold: #A67B43;
    --cream: #FDFBF7;
    --text-muted: #4A3525;
}

container {
    max-width: 1200px; /* Limits the content width on large screens */
    margin: 0 auto;    /* Centers the content */
    padding: 0 20px;
}

.header {
    display: flex; justify-content: space-between; align-items: center;
    padding: 15px 40px; background: var(--dark-brown);
    position: relative; top: 0; width: 100%; z-index: 999;
    border-bottom: 2px solid var(--light-gold); box-sizing: border-box;
}
.left { display: flex; align-items: center; }
.logo { height: 150px; width: 150px; margin-right: 20px; border-radius: 50%; border: 2px solid var(--gold); }

.text-container { display: flex; flex-direction: column; width: 100%; }
.name-en { font-family: 'MMC', serif; font-size: 35px; font-weight: 900; color: var(--gold); margin: 0; letter-spacing: 2px; }
.tag-en { color: var(--cream); font-family: 'MMC', sans-serif; font-size: 20px; margin: 0; margin-left: 5px; margin-top: -5px; letter-spacing: 1px; }

.menu { cursor: pointer; }
.menu span { display: block; width: 35px; height: 4px; background: var(--gold); margin: 6px; border-radius: 10px; }

/* DRAWER */
.drawer { position: fixed; right: -320px; top: 0; width: 300px; height: 8%; background: var(--dark-brown); transition: 0.4s; z-index: 1001; overflow-y: auto; border-left: 2px solid var(--light-gold); }
.drawer.active { right: 0; }
.drawer a:not(.close) { display: block; color: var(--cream); text-decoration: none; padding: 20px 30px; font-size: 18px; font-weight: 600; border-bottom: 1px solid rgba(197, 160, 89, 0.2); transition: 0.3s; width: 100%; box-sizing: border-box; }
.drawer a:not(.close):hover { background: rgba(197, 160, 89, 0.15); color: var(--gold); border-left: 8px solid var(--gold); padding-left: 38px; }
.close { color: var(--gold); font-size: 40px; padding: 15px 30px; text-align: right; cursor: pointer; border-bottom: 1px solid rgba(197, 160, 89, 0.2); }

/* HERO */
.hero { position: relative; height: 400px; overflow: hidden; margin-top: 0px; background-color: var(--dark-brown); }
.hero-img { position: relative; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; opacity: 1; }
.overlay { position: absolute; inset: 0; background: linear-gradient(to bottom, rgba(45,27,18,0.2) 0%, rgba(45,27,18,0.9) 100%); display: flex; flex-direction: column; justify-content: center; align-items: center; color: white; text-align: center; padding: 20px; }
.overlay h1 { font-family: 'Lora', serif; font-size: 68px; margin: 10px; color: var(--gold); text-shadow: 2px 2px 8px rgba(0,0,0,0.8); }
.overlay p { font-size: 24px; letter-spacing: 2px; margin-bottom: 30px; font-weight: 600; }
.btn { background: var(--light-gold); color: white; padding: 15px 35px; border-radius: 30px; margin: 8px; display: inline-block; text-decoration: none; font-weight: bold; font-size: 18px; transition: 0.3s; }
.btn:hover { background: var(--gold); }

/* SECTIONS & GRIDS */
.section { padding: 80px 10%; }
.title { font-family: 'Lora', serif; font-size: 60px; color: var(--dark-brown); text-align: center; margin-bottom: 20px; }
.para { text-align: center; font-size: 35px; color: var(--text-muted); line-height: 1.8; max-width: 3000px; margin: 0 auto 40px auto; }

.grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(400px, 1fr)); gap: 40px; }
.grid-3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px; margin-top: 30px; }


/* CAROUSEL CARDS FOR ADVANTAGE SECTION */
.carousel-card {
    min-height: 230px; /* Prevents the card from jumping as text changes */
    display: flex;
    flex-direction: column;
}
.carousel-container {
    position: relative;
    flex-grow: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    margin-top: 10px;
    font-size: 30px;
}
.carousel-item {
    display: none;
    animation: fadeSlideUp 0.5s ease-in-out;
}
.carousel-item.active {
    display: block;
}
.carousel-item h4 {
    color: var(--light-gold);
    font-size: 34px;
    margin-bottom: 30px;
    margin-top:-10px;
    font-family: 'Lora', serif;
}
.carousel-item p {
    color: var(--text-muted);
    font-size: 18px;
    line-height: 1.6;
    margin: 0;
}
@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(15px); }
    to { opacity: 1; transform: translateY(0); }
}

/* GAUTRAA GALLERY STYLING */
.gallery-wrapper {
    background: var(--dark-brown);
    padding: 80px 10%;
    text-align: center;
    border-top: 2px solid var(--light-gold);
    border-bottom: 2px solid var(--light-gold);
}
.gallery-wrapper .title {
    color: var(--gold); /* Override title color for dark background */
}
.gallery-container {
    max-width: 1000px;
    height: 400px;
    margin: 40px auto 0 auto;
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 15px;
    overflow: hidden;
}
.gallery-slide {
    width: 60%; 
    height: 70%;
    transition: all 0.6s ease-in-out;
    filter: brightness(0.4);
    transform: scale(0.9);
}
.gallery-slide.active {
    filter: brightness(1);
    transform: scale(1.2);
    border: 2px solid var(--gold);
    box-shadow: 0 0 20px rgba(197, 160, 89, 0.4);
    border-radius: 12px;
    z-index: 1;
}
.gallery-slide img { 
    width: 100%; height: 100%; object-fit: cover; border-radius: 10px; 
}


/* CARDS */
.card { background: white; padding: 40px; border-radius: 15px; box-shadow: 0 10px 30px rgba(45,27,18,0.05); border-top: 4px solid var(--light-gold); transition: 0.3s; }
.card:hover { transform: translateY(-5px); box-shadow: 0 15px 40px rgba(45,27,18,0.1); }
.card h3 { font-family: 'Lora', serif; color: var(--dark-brown); font-size: 36px; margin-top: 0;text-align:center; margin-bottom: 20px; border-bottom: 1px solid #eee; padding-bottom: 10px; }
.card ul { padding-left: 20px; color: var(--text-muted); font-size: 20px;text-align:center; line-height: 1.8; }
.card li { margin-bottom: 10px;text-align:center; }

/* INVESTMENT SPECIFIC STYLING */
.invest-highlight { background: var(--dark-brown); color: white; border-top: none; }
.invest-highlight h3 { color: var(--gold); border-bottom: 1px solid rgba(197, 160, 89, 0.3); }
.invest-highlight ul { color: var(--cream); }
.invest-highlight strong { color: var(--light-gold); }

/* VERTICAL SCROLLING INVESTMENT SECTION */
.invest-section {
    background: var(--dark-brown);
    padding: 80px 10%;
    display: grid;
    grid-template-columns: 1fr 1fr; /* Two columns: Text on left, Scroller on right */
    gap: 60px;
    align-items: center;
    border-top: 2px solid var(--gold);
    border-bottom: 2px solid var(--gold);
}

.invest-text h2 {
    color: var(--gold);
    font-family: 'Lora', serif;
    font-size: 48px;
    margin-bottom: 20px;
    line-height: 1.2;
}

.invest-text p {
    color: var(--cream);
    font-size: 20px;
    line-height: 1.6;
    opacity: 0.9;
}

.vertical-carousel {
    height: 500px;
    overflow: hidden;
    position: relative;
    border-radius: 20px;
    /* This creates a beautiful fading effect at the top and bottom */
    -webkit-mask-image: linear-gradient(to bottom, transparent, black 5%, black 95%, transparent);
    mask-image: linear-gradient(to bottom, transparent, black 5%, black 95%, transparent);
}

.vertical-track {
    display: flex;
    flex-direction: column;
    gap: 20px;
    /* 20 seconds for a full loop, adjust to speed up or slow down */
    animation: scrollUp 25s linear infinite; 
}

/* Pause the scrolling when the user hovers over it to read */
.vertical-track:hover {
    animation-play-state: paused;
}

.v-card {
    background: #CDC6BA; /* Elegant Grey-Brown */
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 10px 20px rgba(0,0,0,0.5);
    border-left: 6px solid var(--light-gold);
    margin: 0 10px; /* Slight margin to prevent shadow clipping */
}

.v-card h3 {
    color: var(--dark-brown);
    font-family: 'Lora', serif;
    font-size: 24px;
    margin: 0 0 10px 0;
    border-bottom: 1px solid rgba(45,27,18,0.2);
    padding-bottom: 10px;
}

.v-card p {
    color: var(--dark-brown);
    font-size: 18px;
    margin: 0;
    line-height: 1.5;
    font-weight: 600;
}

/* The animation moves the track up by exactly half its height to loop seamlessly */
@keyframes scrollUp {
    0% { transform: translateY(0); }
    100% { transform: translateY(calc(-50% - 10px)); } 
}

/* Responsive adjustment for smaller screens */
@media (max-width: 900px) {
    .invest-section { grid-template-columns: 1fr; text-align: center; }
}


.price-box { background: rgba(197, 160, 89, 0.1); padding: 20px; border-radius: 10px; margin-bottom: 15px; border-left: 4px solid var(--gold); }
.price-box h4 { margin: 0 0 5px 0; color: var(--dark-brown); font-size: 20px; }
.price-box p { margin: 0; color: var(--text-muted); font-size: 16px; }

/* FOOTER */
.footer { 
    background: var(--dark-brown); 
    color: white; 
    padding: 60px 10%; 
    text-align: center; 
    border-top: 5px solid var(--gold); 
}
.footer-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 30px;
    margin-top: 40px;
}
.footer-qr { 
    width: 120px; 
    height: 120px; 
    margin-bottom: 10px; 
    border: 2px solid var(--gold); 
    border-radius: 10px; 
    background: white; /* Keeps QR scannable */
}
.footer-social-wrapper {
    display: flex;
    justify-content: center;
    gap: 15px;
    margin-top: 15px;
}
.social-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    text-decoration: none;
    color: var(--cream);
    font-size: 14px;
    transition: 0.3s;
}
.social-item:hover { 
    color: var(--gold); 
    transform: translateY(-3px);
}

@media (min-width: 1024px) {
    /* Shrink the header text for desktop */
    .name-en { font-size: 56px !important; }
    .tag-en { font-size: 30px !important; }
    
    /* Shrink the hero title */
    .overlay h1 { font-size: 48px !important; }
    .overlay p { font-size: 20px !important; }
    
    /* Shrink titles */
    .title { font-size: 32px !important; }
    .para { font-size: 16px !important; }
}

/* Styling for the floating message box */
.msg-box { 
    display: none; 
    position: fixed; 
    bottom: 90px; 
    right: 30px; 
    width: 320px; 
    background: #FDFBF7; 
    padding: 20px; 
    border-radius: 15px; 
    box-shadow: 0 10px 30px rgba(0,0,0,0.3); 
    z-index: 9999; 
    border: 2px solid #C5A059; 
}

"""

HEADER_SECTION = f"""
<div class="header">
    <div class="left">
        <img class="logo" src="data:image/jpeg;base64,{logo_b64}" alt="Gautraa Logo">
        <div class="text-container">
            <h1 class="name-en">GAUTRAA</h1>
            <div class="tag-en">by Nature's Cluster</div>
        </div>
    </div>
    <div class="menu" onclick="toggleDrawer()">
        <span></span><span></span><span></span>
    </div>
</div>

<div id="drawer" class="drawer">
    <div class="close" onclick="toggleDrawer()">&times;</div>
    <a href="/" target="_parent">Back to Nature's Cluster</a>
    <a href="#about" onclick="toggleDrawer()">Our Initiative</a>
    <a href="#benefits" onclick="toggleDrawer()">What You Get</a>
    <a href="#investment" onclick="toggleDrawer()">Investment Model</a>
    <a href="#contact" onclick="toggleDrawer()">Contact Us</a>
</div>
"""


HERO_SECTION = f"""
<div class="hero">
    <!-- Changed from <img> to <video> and updated the data type to video/mp4 -->
    <video class="hero-img" autoplay muted loop playsinline>
        <source src="data:video/mp4;base64,{hero_b64}" type="video/mp4">
    </video>
    <div class="overlay">
        <h1>Adopt a Cow - Be a Part of Farming</h1>
        <p>Scientific Management • Ethical Animal Care • Sustainable Agriculture</p>
        <div><a href="#investment" class="btn">Explore Investment</a></div>
    </div>
</div>
"""
CONTENT_SECTIONS = f"""
<div id="about" class="section">
    <h2 class="title">Our Cattle Rearing Initiative</h2>
    <p class="para">Gautraa’s cattle rearing initiative is more than an investment—it is a commitment to preserving the rich heritage of native cattle breeds and restoring ecological harmony. By seamlessly merging ethical, cruelty-free animal husbandry with regenerative agriculture, our <strong>'Adopt a Cow'</strong> program allows you to actively participate in a sustainable future. Together, we are building a legacy that heals the soil through natural bio-inputs, honors the biological rhythms of our livestock, and cultivates shared prosperity for conscious adopters and rural farming communities alike.</p>
</div>

<div id="benefits" class="section" style="background: rgba(166, 123, 67, 0.05);">
    <h2 class="title">The Gautraa Advantage</h2>
    <div class="grid-2">
        <!-- Column 1: What You Get -->
        <div class="card carousel-card">
            <h3 style="text-align: center;">What You Get</h3>
            <div class="carousel-container" id="carousel-get">
                <div class="carousel-item active">
                    <h4>A Bond of Stewardship</h4>
                    <p>Hold an official certificate honoring your commitment to a native cow.</p>
                </div>
                <div class="carousel-item">
                    <h4>Heartfelt Connections</h4>
                    <p>Receive heartwarming photo updates and regular veterinary reports.</p>
                </div>
                <div class="carousel-item">
                    <h4>Bountiful Harvest Share</h4>
                    <p>Enjoy your portion of pure, nutrient-dense A2 milk or its revenue.</p>
                </div>
                <div class="carousel-item">
                    <h4>Welcome to the Farm</h4>
                    <p>An open invitation to visit our serene pastures and meet your cattle.</p>
                </div>
            </div>
        </div>

        <!-- Column 2: Why Cattle Rearing -->
        <div class="card carousel-card">
            <h3 style="text-align: center;">Why Cattle Rearing?</h3>
            <div class="carousel-container" id="carousel-why">
                <div class="carousel-item active">
                    <h4>Nurtures the Ecosystem</h4>
                    <p>Sustains the natural balance of traditional organic farming.</p>
                </div>
                <div class="carousel-item">
                    <h4>Gifts of Nature</h4>
                    <p>Provides life-giving milk and essential organic bio-inputs.</p>
                </div>
                <div class="carousel-item">
                    <h4>Heals the Earth</h4>
                    <p>Breathes vitality back into the soil, ensuring the land thrives for generations.</p>
                </div>
                <div class="carousel-item">
                    <h4>Uplifts Farming Families</h4>
                    <p>Secures a dignified, steady livelihood for our local communities.</p>
                </div>
            </div>
        </div>
    </div>
</div>

<div id="gallery" class="section gallery-wrapper">
    <h2 class="title">The Gautraa's Gallery</h2>
    <p class="para" style="color: var(--cream); margin-bottom: 20px;">A glimpse into the life, care, and serene environment of our native cattle.</p>
    <div class="gallery-container">
        {gallery_html}
    </div>
</div>

<div class="section">
    <h2 class="title">We Ensure Excellence</h2>
    <div class="grid-2">
        <div class="card">
            <h3>Wholesome Nutrition</h3>
            <p style="color:#4A3525; font-size:20px; line-height:1.6;text-align:center;">A naturally balanced, organic diet of fresh green pastures and dry fodder to keep our cows healthy, happy, and nourished.</p>
        </div>
        <div class="card">
            <h3>Stress-Free Sanctuaries</h3>
            <p style="color:#4A3525; font-size:20px;text-align:center; line-height:1.6;">Spacious, airy, and immaculate shelters designed so our cattle can rest, socialize, and thrive in complete comfort.</p>
        </div>
        <div class="card">
            <h3>Tender Veterinary Care</h3>
            <p style="color:#4A3525; font-size:20px;text-align:center;  line-height:1.6;">Gentle, routine health check-ups and holistic treatments by experienced veterinarians who truly care about animal welfare.</p>
        </div>
        <div class="card">
            <h3>Heartwarming Connections</h3>
            <p style="color:#4A3525; font-size:20px;text-align:center;  line-height:1.6;">Regular photos, videos, and stories directly from the farm, keeping you closely bonded with your adopted cow.</p>
        </div>
    </div>
</div>

<div id="investment" class="invest-section">
    <div class="invest-text">
        <h2>A Secure Investment Ecosystem</h2>
        <p styele:"font-size:30px";>Step into an agricultural partnership where your wealth is safeguarded by nature and guaranteed by our uncompromising operational standards. Explore the structural benefits of our Modern Alchemist model.</p>
    </div>
    
    <div class="vertical-carousel">
        <div class="vertical-track">
            <!-- Set 1 of 6 Cards -->
            <div class="v-card">
                <h3>Ironclad Roots</h3>
                <p>A 100% buy-back guarantee on your ₹3,00,000 investment. Safe, secure, grounded.</p>
            </div>
            <div class="v-card">
                <h3>Rhythmic Returns</h3>
                <p>A guaranteed minimum of ₹40,000, flowing to you naturally at the end of each cycle.</p>
            </div>
            <div class="v-card">
                <h3>Zero Gravity</h3>
                <p>We absorb the risks, the labor, and the liability. You simply enjoy the rewards.</p>
            </div>
            <div class="v-card">
                <h3>Immortal Assets</h3>
                <p>Backed by 5-year comprehensive insurance for absolute, instantaneous cattle replacement.</p>
            </div>
            <div class="v-card">
                <h3>Freedom to Flow</h3>
                <p>Stay for the 15-year masterpiece, or exercise your freedom to exit early.</p>
            </div>
            <div class="v-card">
                <h3>The Transparent Tapestry</h3>
                <p>₹2.2L acquires the cow, with the remainder dedicated entirely to her habitat, health, and security.</p>
            </div>
            
            <!-- Set 2 of 6 Cards (Duplicated for seamless infinite looping) -->
            <div class="v-card">
                <h3>Ironclad Roots</h3>
                <p>A 100% buy-back guarantee on your ₹3,00,000 investment. Safe, secure, grounded.</p>
            </div>
            <div class="v-card">
                <h3>Rhythmic Returns</h3>
                <p>A guaranteed minimum of ₹40,000, flowing to you naturally at the end of each cycle.</p>
            </div>
            <div class="v-card">
                <h3>Zero Gravity</h3>
                <p>We absorb the risks, the labor, and the liability. You simply enjoy the rewards.</p>
            </div>
            <div class="v-card">
                <h3>Immortal Assets</h3>
                <p>Backed by 5-year comprehensive insurance for absolute, instantaneous cattle replacement.</p>
            </div>
            <div class="v-card">
                <h3>Freedom to Flow</h3>
                <p>Stay for the 15-year masterpiece, or exercise your freedom to exit early.</p>
            </div>
            <div class="v-card">
                <h3>The Transparent Tapestry</h3>
                <p>₹2.2L acquires the cow, with the remainder dedicated entirely to her habitat, health, and security.</p>
            </div>
        </div>
    </div>
</div>

<!-- NEW PRODUCTS & EXPERIENCES SECTION -->
<div id="products" class="section">
    <h2 class="title">Our Premium Offerings</h2>
    <p class="para">Experience the purity of Gautraa firsthand. From our farm to your table, we deliver unparalleled quality drawn straight from our native Gir cattle ecosystem.</p>
    
    <div class="grid-2">
        <div class="card" style="text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: space-between;">
            <div>
                <h3 style="font-size: 26px; margin-bottom: 10px;">Monthly Milk Subscription</h3>
                <div style="font-size: 36px; color: var(--gold); font-family: 'Lora', serif; font-weight: bold; margin-bottom: 15px;">₹120 <span style="font-size: 16px; color: var(--text-muted); font-family: 'Cabin', sans-serif;">/ Litre</span></div>
                <p style="color:#4A3525; font-size:18px; line-height:1.6;">Pure, farm-fresh A2 milk delivered directly from our native Gir cows to your doorstep, ensuring unmatched daily vitality.</p>
            </div>
            <a href="#contact" class="btn" style="margin-top: 20px; width: 60%;">Subscribe Now</a>
        </div>
        
        <div class="card" style="text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: space-between;">
            <div>
                <h3 style="font-size: 26px; margin-bottom: 10px;">A2 Pure Gir Cow Ghee</h3>
                <div style="font-size: 36px; color: var(--gold); font-family: 'Lora', serif; font-weight: bold; margin-bottom: 15px;">₹2,500 <span style="font-size: 16px; color: var(--text-muted); font-family: 'Cabin', sans-serif;">/ Litre</span></div>
                <p style="color:#4A3525; font-size:18px; line-height:1.6;">Traditional bilona-churned golden ghee. Handcrafted with care to preserve rich, complex nutrients and authentic aroma.</p>
            </div>
            <a href="#contact" class="btn" style="margin-top: 20px; width: 60%;">Order Now</a>
        </div>
        
        <div class="card" style="text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: space-between;">
            <div>
                <h3 style="font-size: 26px; margin-bottom: 10px;">A2 Curd Subscription</h3>
                <div style="font-size: 36px; color: var(--gold); font-family: 'Lora', serif; font-weight: bold; margin-bottom: 15px;">₹90 <span style="font-size: 16px; color: var(--text-muted); font-family: 'Cabin', sans-serif;">/ Litre</span></div>
                <p style="color:#4A3525; font-size:18px; line-height:1.6;">Thick, probiotic-rich A2 curd set naturally every day, supporting your digestive well-being and holistic health.</p>
            </div>
            <a href="#contact" class="btn" style="margin-top: 20px; width: 60%;">Subscribe Now</a>
        </div>
        
        <div class="card" style="text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: space-between; border-color: var(--gold); background: #FAF7F0;">
            <div>
                <h3 style="font-size: 26px; margin-bottom: 10px;">Farm Visit Experience</h3>
                <div style="font-size: 36px; color: var(--gold); font-family: 'Lora', serif; font-weight: bold; margin-bottom: 15px;">₹2,000 <span style="font-size: 16px; color: var(--text-muted); font-family: 'Cabin', sans-serif;">/ Person (Full Day)</span></div>
                <p style="color:#4A3525; font-size:18px; line-height:1.6;">Immerse yourself in the Gautraa legacy. Escape the city, connect with our gentle cattle, and explore our lush organic ecosystems.</p>
            </div>
            <a href="#contact" class="btn" style="margin-top: 20px; width: 60%; background: var(--dark-brown);">Book a Visit</a>
        </div>
    </div>
</div>
"""
FOOTER_SECTION = f"""
<div id="contact" class="footer">
    <h2 style="color:var(--gold); font-family:'Lora', serif; font-size: 32px; margin-bottom: 20px;">
        "The greatest investment is the one that grows with nature."
    </h2>
    
    <div class="footer-grid">
        <div>
            <h3 style="color:var(--light-gold); margin-bottom: 15px; font-family:'Lora', serif; font-size: 24px;">Contact Us</h3>
            <p style="font-size:16px; margin-bottom: 10px; color:var(--cream);">📞: +91 9591597415</p>
            <p style="font-size:16px; color:var(--cream);">✉️: naturescluster@gmail.com</p>
        </div>
        
        <div>
            <h3 style="color:var(--light-gold); margin-bottom: 15px; font-family:'Lora', serif; font-size: 24px;">Connect With Us</h3>
            <div class="footer-social-wrapper">
                <a href="https://wa.me/yournumber" class="social-item">
                    <img src="https://upload.wikimedia.org/wikipedia/commons/6/6b/WhatsApp.svg" alt="WhatsApp" style="width: 30px; height: 30px; margin-bottom:10px">
                    <span>WhatsApp</span>
                </a>
                <a href="https://instagram.com/yourhandle" class="social-item">
                    <img src="https://upload.wikimedia.org/wikipedia/commons/e/e7/Instagram_logo_2016.svg" alt="Instagram" style="width: 30px; height: 30px; margin-bottom:10px">
                    <span>Instagram</span>
                </a>
                <a href="https://facebook.com/yourhandle" class="social-item">
                    <img src="https://upload.wikimedia.org/wikipedia/commons/b/b8/2021_Facebook_icon.svg" alt="Facebook" style="width: 30px; height: 30px; margin-bottom:10px">
                    <span>Facebook</span>
                </a>
                <a href="https://youtube.com/@yourhandle" class="social-item">
                    <img src="https://upload.wikimedia.org/wikipedia/commons/0/09/YouTube_full-color_icon_%282017%29.svg" alt="YouTube" style="width: 30px; height: 30px; margin-bottom:10px">
                    <span>YouTube</span>
                </a>
            </div>
        </div>
        
        <div>
            <h3 style="color:var(--light-gold); margin-bottom: 15px; font-family:'Lora', serif; font-size: 24px;">Scan for Location</h3>
            <img src="data:image/jpeg;base64,{qr_b64}" class="footer-qr" alt="QR Code">
        </div>
    </div>
</div>
"""


JS_LOGIC = """
<script>
function toggleDrawer() {
    document.getElementById('drawer').classList.toggle('active');
}

// Carousel Logic for The Gautraa Advantage
function startCarousel(containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;
    const items = container.getElementsByClassName('carousel-item');
    let idx = 0;
    
    setInterval(() => {
        // Hide all items
        for (let i = 0; i < items.length; i++) {
            items[i].classList.remove('active');
        }
        // Move to next item
        idx = (idx + 1) % items.length;
        // Show next item
        items[idx].classList.add('active');
    }, 2500); // Set to 2.5 seconds so users have time to read
}

// Initialize carousels
startCarousel('carousel-get');
startCarousel('carousel-why');

// Sliding Gallery Carousel Logic
let gIdx = 1; // Start with the second image as center
const gSlides = document.getElementsByClassName("gallery-slide");

function rotateGallery() {
    if (gSlides.length < 3) return; // Needs at least 3 images to look right

    // Hide all first
    for (let j = 0; j < gSlides.length; j++) {
        gSlides[j].style.display = "none";
        gSlides[j].classList.remove("active");
    }

    // Indices for Left, Center, Right
    let left = (gIdx - 1 + gSlides.length) % gSlides.length;
    let center = gIdx;
    let right = (gIdx + 1) % gSlides.length;

    // Display the three visible images
    gSlides[left].style.display = "block";
    gSlides[center].style.display = "block";
    gSlides[right].style.display = "block";

    // Highlight the center one
    gSlides[center].classList.add("active");

    // Increment index to move forward
    gIdx = (gIdx + 1) % gSlides.length;
}

if (gSlides.length >= 3) {
    rotateGallery(); // Initial call
    setInterval(rotateGallery, 2500); // Rotates every 2.5 seconds
} else if (gSlides.length > 0) {
    // If fewer than 3, just display them statically
    for (let j = 0; j < gSlides.length; j++) {
        gSlides[j].style.display = "block";
    }
}
</script>
"""

def send_inquiry(name, phone, email, query):
    formspree_url = "https://formspree.io/f/xkoagyqj" 
    data = {
        "Name": name,
        "Phone": phone,
        "Email": email,
        "Query": query
    }
    try:
        response = requests.post(formspree_url, data=data)
        return response.status_code == 200
    except:
        return False

    
def send_otp_via_google(client_email, otp):
    google_script_url = "https://script.google.com/macros/s/AKfycbzMzSLRXxtW1RjGM4vGiHCOm8CTViPPom3FR6nq_8vfeXcIo5MQ1-Ip_Vy1DZZAFGM/exec" 
    payload = {"email": client_email, "otp": otp}
    
    try:
        response = requests.post(google_script_url, json=payload)
        # This will show you the exact error Google is sending back
        if response.status_code != 200:
            st.error(f"Google Script returned: {response.status_code} - {response.text}")
        return response.status_code == 200
    except Exception as e:
        st.error(f"Connection Error: {e}")
        return False

# --- UPDATED: DIALOG & BUTTON ---

@st.dialog("Access Brochure & Contact Us")
def contact_brochure_dialog():
    # 1. State initialization
    if "step" not in st.session_state:
        st.session_state.step = "form"

    # 2. STEP 1: FORM
    if st.session_state.step == "form":
        st.write("Please fill in your details to receive an OTP.")
        with st.form("contact_form", clear_on_submit=False):
            name = st.text_input("Name", key="u_name")
            phone = st.text_input("Contact No:", key="u_phone")
            email = st.text_input("Email", key="u_email")
            query = st.text_area("Your Query", key="u_query")
            
            if st.form_submit_button("Send OTP"):
                if name and phone and email:
                    st.session_state.otp = generate_otp()
                    # Trigger the Google Script
                    success = send_otp_via_google(email, st.session_state.otp)
                    if success:
                        send_inquiry(name, phone, email, f"Query: {query}")
                        st.session_state.step = "verify"
    
                    else:
                        st.error("Failed to send OTP.")
                else:
                    st.error("Please fill in all details.")

    # 3. STEP 2: VERIFY
    elif st.session_state.step == "verify":
        st.info("OTP sent automatically to your email. Please enter it below.")
        user_otp = st.text_input("Enter OTP", key="u_otp")
        if st.button("Verify OTP", key="verify_btn"):
            if user_otp == st.session_state.otp:
                st.session_state.step = "success"

            else:
                st.error("Invalid OTP. Try again.")

    # 4. STEP 3: SUCCESS (Download persistent)
    elif st.session_state.step == "success":
        st.success("Verification successful!")
        
        # This button is outside a form, so it will NOT refresh or close the dialog
        serve_brochure()
        
        st.write("---")
        if st.button("Close Window", key="close_btn"):
            # Only reset when the user explicitly clicks close
            st.session_state.step = "form"
            st.session_state.otp = None
            st.rerun()
# --- THE FLOATING BUTTON THAT OPENS THE DIALOG ---
# This button must be outside the dialog function itself
if st.button("✉️", key="contact_btn"):
    contact_brochure_dialog()

st.markdown("""
<style>
div[data-testid="stButton"] button{
    position: fixed !important;
    bottom: 25px !important;
    right: 25px !important;
    width: 65px !important;
    height: 65px !important;
    border-radius: 50% !important;
    font-size: 18px !important;
    z-index: 999999 !important;
}
</style>
""", unsafe_allow_html=True)

# --- ASSEMBLY ---
full_html = f"""
<!DOCTYPE html>
<html>
<head><style>{CSS_STYLES}</style></head>
<body>
{HEADER_SECTION}
{HERO_SECTION}
{CONTENT_SECTIONS}
{FOOTER_SECTION}
{JS_LOGIC}
</body>
</html>
"""

components.html(full_html, height=4800, width=9600, scrolling=True)