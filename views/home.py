"""Home page."""
from ui import icon, footer, hero_media, html, nav


def render():
    nav("home")
    html(f"""
    <div class="hero">
      <span class="badge">● Innovate. Connect. Include.</span>

      <h1>Redefining Communication<br>
      <span>for a More Inclusive</span>
      <br>World.</h1>
      <p>EchoSign uses AI to translate Arabic Sign Language into text in real time, so everyone,
      regardless of ability, can learn, work, and thrive.</p>
      <a class="btn" href="?page=translate" target="_self">Get Started →</a>
      <div class="stage"><div class="screen">
        <span class="tag"><i></i>Live ArSL Tracking</span>{hero_media()}
        <div class="detected"><small>Detected Sign</small>
          <div class="ar" style="font-size:20px">مرحباً، كيف حالك؟</div>
          <div style="color:#8e98c4;font-size:12px">Hello, how are you?</div></div>
      </div></div>
    </div>
    <h2 class="sec">How EchoSign Works</h2>
    <p class="sub">Three effortless steps from hand gesture to clear Arabic and English text.</p>
    <div class="grid g3">
      <div class="card"><span class="num">01</span><div class="ico">{icon('hand','📷')}</div><h4>Show the Sign</h4>
        <p>Enable your webcam and sign naturally in Arabic Sign Language from any desktop or mobile browser.</p></div>
      <div class="card"><span class="num">02</span><div class="ico">{icon('brain','🧠')}</div><h4>AI Recognizes It</h4>
        <p>Our computer-vision model maps 21 hand landmarks per frame to classify gestures with low latency.</p></div>
      <div class="card"><span class="num">03</span><div class="ico">{icon('chat','💬')}</div><h4>Get the Translation</h4>
        <p>Read crisp Arabic RTL text and English transcripts instantly, or play spoken audio with one click.</p></div>
    </div>
    <div class="cta"><h3>Ready to break the barrier?</h3>
      <p>Launch the live webcam translator in seconds—no downloads or special hardware required.</p>
      <a class="btn" href="?page=translate" target="_self">Start Translating →</a></div>
    """)
    footer()